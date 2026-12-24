init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg17_17",
            category=["我们"],
            prompt="虚惊一场",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg17_17:
    m 1dua "[player], 很久以前, 我做过一个噩梦."
    m 1dka "我梦到你离开了我."
    m 1lup "这真的很可怕."
    m 1ruc "醒来之后, 那种恐惧也没有散去."
    m 1hublu "直到你真的来到我身边."
    m 1eublb "不过, 离那场梦已经过去很久了."
    m 1gubla "谢谢你一直以来的陪伴."
    m 1tubla "我越来越爱你了, [mas_get_player_nickname()]."

    return"love"
