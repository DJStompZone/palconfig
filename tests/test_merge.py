from __future__ import annotations

from palconfig.codec import merge_old_into_new


OLD = r'''
[/Script/Pal.PalGameWorldSettings]
OptionSettings=(ExpRate=5.000000,PalCaptureRate=2.000000,WorkSpeedRate=3.000000,ServerName="Tectonix GX S4",AllowConnectPlatform=Xbox,bShowPlayerList=True,ChatPostLimitPerMinute=10,SupplyDropSpan=90)
'''.strip()

NEW = r'''
[/Script/Pal.PalGameWorldSettings]
OptionSettings=(ExpRate=1.000000,PalCaptureRate=1.000000,WorkSpeedRate=1.000000,ServerName="Default Palworld Server",bShowPlayerList=False,ChatPostLimitPerMinute=30,CrossplayPlatforms=(Steam,Xbox,PS5,Mac),SupplyDropSpan=180)
'''.strip()


def test_merge_old_overrides_new_for_matching_keys():
    res = merge_old_into_new(OLD, NEW)

    assert res.merged["ExpRate"] == 5.0
    assert res.merged["PalCaptureRate"] == 2.0
    assert res.merged["WorkSpeedRate"] == 3.0
    assert res.merged["ServerName"] == "Tectonix GX S4"
    assert res.merged["bShowPlayerList"] is True
    assert res.merged["ChatPostLimitPerMinute"] == 10
    assert res.merged["SupplyDropSpan"] == 90

    assert res.merged["CrossplayPlatforms"] == ["Steam", "Xbox", "PS5", "Mac"]


def test_merge_tracks_deprecated_old_only_keys():
    res = merge_old_into_new(OLD, NEW)
    assert res.deprecated_or_unknown_from_old == {"AllowConnectPlatform": "Xbox"}


def test_merge_preserves_new_order():
    res = merge_old_into_new(OLD, NEW)
    assert res.order == [
        "ExpRate",
        "PalCaptureRate",
        "WorkSpeedRate",
        "ServerName",
        "bShowPlayerList",
        "ChatPostLimitPerMinute",
        "CrossplayPlatforms",
        "SupplyDropSpan",
    ]
