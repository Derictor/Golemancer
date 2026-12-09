"""Standalone regression test for a Golemancer or BlackDrs experimental class-filter branch.

Verifies that all initial class skills remain guaranteed and checks the candidate
against the exact pre-pilot Git commit, ignoring only the intended filter changes.
Runs on Python standard library; no game launch and no game/save writes.
"""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import sys

repo=Path(__file__).resolve().parents[1]
packfile="DATABASE_SKILLS_PACKS.xml"
skillfile="DATABASE_SKILLS_1_NATURAL.xml"
entries={
"Golemancer":{
 "base":"6d299da",
 "packs":{
  "SKILL_PACK-YURI_CLASSE":("ClassGolemancer",["SKILL-YURI_CLASSE","SKILL-YURI_FORJA_VIVA","SKILL-YURI_FORNAR","SKILL-YURI_BATISMO","SKILL-YURI_APRENDIZ"]),
  "SKILL_PACK-HALF_ARGILA_CLASSE":("HalfArgila",["SKILL-HALF_ARGILA_CLASSE"]),
  "SKILL_PACK-HALF_BRASA_CLASSE":("HalfBrasa",["SKILL-HALF_BRASA_CLASSE"]),
  "SKILL_PACK-HALF_OBSIDIANA_CLASSE":("HalfObsidiana",["SKILL-HALF_OBSIDIANA_CLASSE"]),
  "SKILL_PACK-HALF_NEBULINA_CLASSE":("HalfNebulina",["SKILL-HALF_NEBULINA_CLASSE"]),
 }},
"BlackDrs":{
 "base":"b2f778d",
 "packs":{"SKILL_PACK-BD_CLASSE":("ClassBlackDrs",["SKILL-BD_CLASSE","SKILL-BD_SONO","SKILL-BD_MATRIX"])}
}}
def command(*args):
    return subprocess.check_output(["git","-c",f"safe.directory={repo.as_posix()}","-C",str(repo),*args])
def original(path,commit):
    return ET.fromstring(command("show",f"{commit}:{path}").decode("utf-8-sig"))
def current(path):
    return ET.parse(repo/path).getroot()
matches=[k for k in entries if any(p.startswith("SKILL_PACK-YURI") if k=="Golemancer" else p.startswith("SKILL_PACK-BD") for p in [x.tag for x in current(packfile)])]
assert len(matches)==1,"Cannot identify repository"
kind=matches[0]
plan=entries[kind]
base=plan["base"]
oldp={x.tag:x for x in original(packfile,base)}
newp={x.tag:x for x in current(packfile)}
olds={x.tag:x for x in original(skillfile,base)}
news={x.tag:x for x in current(skillfile)}
subrace=current("DATABASE_SUBRACE.xml")
links={x.find("ClassSkills").get("Value"):x.tag for x in subrace if x.find("ClassSkills") is not None}
for keep in ["DATABASE_SUBRACE.xml","DATABASE_DES_LOCALIZATION.xml","DATABASE_TRAIT_CARDS.xml"]:
    assert ET.canonicalize(ET.tostring(original(keep,base)))==ET.canonicalize(ET.tostring(current(keep))),f"{keep} unexpectedly altered"
checked=0
for pack,(filtername,expected) in plan["packs"].items():
    assert links.get(pack),f"Class pack not assigned to own subrace {pack}"
    old=oldp[pack]
    new=newp[pack]
    group=new.find("SkillGroupFilters").find("SkillGroupSingleFilter")
    assert group.get("Name")==filtername
    assert group.get("Requirement")==old.find("SkillGroupFilters").find("SkillGroupSingleFilter").get("Requirement")
    assert [x.get("Value") for x in new.findall("GuarantedSkill")]==expected
    check=ET.fromstring(ET.tostring(new))
    check.find("SkillGroupFilters").find("SkillGroupSingleFilter").set("Name","Fallback")
    assert ET.tostring(check).strip()==ET.tostring(old).strip(),f"Unrelated pack content altered: {pack}"
    for skill in expected:
        if skill not in news or skill not in olds:raise AssertionError("Missing guaranteed skill "+skill)
        if any(x.get("Value")=="Fallback" for x in olds[skill].findall("SkillGroupFilter")):
            clone=ET.fromstring(ET.tostring(news[skill]))
            nodes=clone.findall("SkillGroupFilter")
            assert len(nodes)==1 and nodes[0].get("Value")==filtername,skill
            nodes[0].set("Value","Fallback")
            assert ET.tostring(clone).strip()==ET.tostring(olds[skill]).strip(),"Skill other than filter was changed: "+skill
        else:
            assert ET.tostring(news[skill]).strip()==ET.tostring(olds[skill]).strip(),"Unrelated skill changed: "+skill
        checked+=1
print(f"PASS {kind}: {len(plan['packs'])} class packs and {checked} guaranteed skills preserved; only filter names changed.")
print("PASS: subraces, localizations, trait cards and base gameplay identical to original commit.")
print("PENDING: in-game A/B tests. Do not assume class isolation is proven in the engine.")
