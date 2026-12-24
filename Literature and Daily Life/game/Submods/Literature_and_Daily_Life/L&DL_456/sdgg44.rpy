init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg44_44",
            category=["科学"],
            prompt="怀疑与求真",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg44_44:
    m 1eub "[player], 你知道地平说吗?"
    m 3eub "对, 就是认为地球是平的那种说法."
    m 4eua "其实早在麦哲伦环球航行之前, 地球是圆的就已经是常识了."
    m 5lua "但到现在, 依然有人相信地平说."
    m 5dua "信的人甚至还成立了一个地平说协会."
    m 2eua "这个组织里, 甚至有一些社会知名人士."
    m 3eua "每年也会举办地平说的国际研讨会."
    m 4dub "[player], 你知道我为什么想跟你聊这个吗?"
    m 4tud "在人类走进现代物理学之前, 正是有一小部分人不肯相信大家都在信的东西, 才把知识往前推了一步."
    m 4hua "我不是说他们是对的. 但那种敢怀疑的劲儿, 确实值得学."
    m 4eud "只不过, 光怀疑还不够, 后面还得有一步: 去求证."
    return
