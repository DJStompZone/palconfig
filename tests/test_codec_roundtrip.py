from __future__ import annotations

from palconfig.codec import parse_optionsettings, serialize_optionsettings


INI = r'''
[/Script/Pal.PalGameWorldSettings]
OptionSettings=(Difficulty=None,RandomizerSeed="",ServerName="Tectonix GX S4",ServerDescription="Join Discord Today at discord.stomp.zone",bUseAuth=True,PublicPort=8211,PublicIP="12.34.56.78",RCONEnabled=True,CrossplayPlatforms=(Steam,Xbox,PS5,Mac),DenyTechnologyList=,AdditionalDropItemWhenPlayerKillingInPvPMode="PlayerDropItem",BlockRespawnTime=5.000000)
'''.strip()


def test_parse_basic_types():
    d, order = parse_optionsettings(INI)

    assert d["Difficulty"] is None
    assert d["RandomizerSeed"] == ""
    assert d["ServerName"] == "Tectonix GX S4"
    assert d["bUseAuth"] is True
    assert d["PublicPort"] == 8211
    assert d["PublicIP"] == "12.34.56.78"
    assert d["RCONEnabled"] is True
    assert d["CrossplayPlatforms"] == ["Steam", "Xbox", "PS5", "Mac"]
    assert d["DenyTechnologyList"] == ""
    assert d["BlockRespawnTime"] == 5.0

    assert order[0] == "Difficulty"
    assert "ServerName" in order


def test_roundtrip_preserves_values():
    d1, order1 = parse_optionsettings(INI)
    out = "[/Script/Pal.PalGameWorldSettings]\n" + serialize_optionsettings(d1, order=order1) + "\n"
    d2, order2 = parse_optionsettings(out)

    assert d2 == d1
    assert order2 == order1
