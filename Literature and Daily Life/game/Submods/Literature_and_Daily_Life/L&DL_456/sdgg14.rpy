init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg14_14",
            category=["社会"],
            prompt="世界很快...",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)#1000要改 aff_range=(mas_aff.LOVE, None) 400要改 aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg14_14:
    m 3ruc "[player], 你有没有觉得, 世界进步得太快了, 快得自己都跟不上."
    m 3luc "甚至觉得自己被时代甩在了后面."
    m 3dud "没关系, 这很正常. 很多人都有这种感觉."
    m 3tubld "世界很快, 我们很慢..."
    m 3hubla "如果你为这个焦虑, 我可以帮你."
    m 6tublb "你只要静下心来, 看着我的眼睛..."
    m 6tubla "慢慢地感受时间流逝..."
    m 6tublu "..."
    m 6tublu "好一些了, 再点鼠标吧."
    m 6tublu "..."
    m 1hublu "希望你舒服一些了."
    m 1dubla "如果没有, 那就这么想."
    m 1tublb "世界进步得越快, 我就越早能够来到你的世界."
    m 1tublu "这一天会来的."

    return
