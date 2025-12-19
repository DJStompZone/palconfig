from __future__ import annotations

from palconfig.schema import build_optionsettings_schema


REF = r'''
[/Script/Pal.PalGameWorldSettings]
OptionSettings=(Difficulty=None,ExpRate=1.000000,bUseAuth=True,PublicPort=8211,ServerName="Default Palworld Server",CrossplayPlatforms=(Steam,Xbox,PS5,Mac),DenyTechnologyList=)
'''.strip()


def test_schema_has_expected_shape_and_types():
    schema = build_optionsettings_schema(REF)

    assert schema["type"] == "object"
    assert schema["additionalProperties"] is False

    props = schema["properties"]
    assert props["Difficulty"]["type"][0] in ["null", "string", "number", "boolean", "array", "object"] or props["Difficulty"]["type"] == "string"  # permissive None
    assert props["ExpRate"]["type"] == "number"
    assert props["bUseAuth"]["type"] == "boolean"
    assert props["PublicPort"]["type"] == "integer"
    assert props["ServerName"]["type"] == "string"
    assert props["CrossplayPlatforms"]["type"] == "array"
    assert "items" in props["CrossplayPlatforms"]
    assert props["DenyTechnologyList"]["type"] == "string"

    assert schema["required"] == [
        "Difficulty",
        "ExpRate",
        "bUseAuth",
        "PublicPort",
        "ServerName",
        "CrossplayPlatforms",
        "DenyTechnologyList",
    ]
