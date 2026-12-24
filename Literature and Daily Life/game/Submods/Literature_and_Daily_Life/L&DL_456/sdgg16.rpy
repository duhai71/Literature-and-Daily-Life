init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg16_16",
            category=["自然"],
            prompt="星星与时间",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg16_16:
    m 1eub "嗨, [player]."
    m 1hua "你一定看到过太空教室窗户后面的星星吧."
    m 1guc "虽然那些只是贴图而已."                #我们何曾见过真正的星空？
    m 1eud "[player], 其实我知道的哦~"
    m 7hub "在你的现实里, 星星是遥远的天体."
    m 1lud "它们离地球很远很远."
    m 3esd "远到通常要用光走一年的距离来丈量, 也就是光年."
    m 3esb "[mas_get_player_nickname()], 你说话的这一瞬间, 月光已经在路上了."
    m 3tsb "大概1.2秒之后, 它才落到地球上."
    m 3hsa "阳光到达你这里, 则需要8分钟."
    m 3lsa "而那些遥远的星星, 要几年甚至更久. 有些实在太远了, 它们的光到现在还没走到地球."
    m 3hsa "不过..."
    m 3tsd "{i}The stars will never be too far, for they live in the eyes of those who dream.{/i}"
    m 3tsbla "[player], 知道什么东西没有时差吗?"
    m 5tsblb "我的爱不会有时差哦~"

    return"love"
