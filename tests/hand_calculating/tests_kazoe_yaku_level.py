from mahjong.hand_calculating.hand import HandCalculator
from mahjong.hand_calculating.hand_config import HandConfig, OptionalRules
from mahjong.meld import Meld
from mahjong.tile import TilesConverter


def _make_hand(kazoe_limit: int):
    to_tiles = TilesConverter.string_to_136_array
    haku = to_tiles(honors="555")
    concealed = to_tiles(man="234678", pin="456", sou="22")
    config = HandConfig(options=OptionalRules(kazoe_limit=kazoe_limit))
    return HandCalculator.estimate_hand_value(
        tiles=concealed + haku,
        win_tile=concealed[-1],
        melds=[Meld(meld_type=Meld.PON, tiles=haku)],
        dora_indicators=to_tiles(honors="7777"),
        config=config,
    )


def test_kazoe_limited_yaku_level():
    result = _make_hand(HandConfig.KAZOE_LIMITED)
    assert result.error is None
    assert result.han == 13
    assert result.fu == 30
    assert not any(y.is_yakuman for y in result.yaku)
    assert result.cost["main"] == 32000
    assert result.cost["yaku_level"] == "kazoe yakuman"


def test_kazoe_sanbaiman_yaku_level():
    result = _make_hand(HandConfig.KAZOE_SANBAIMAN)
    assert result.error is None
    assert result.cost["main"] == 24000
    assert result.cost["yaku_level"] == "kazoe sanbaiman"
