init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg28_28",
            category=["花朵"],
            prompt="无尽夏",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg28_28:
    m 3hua "[player], 我想向你介绍一种花."
    m 3tub "是无尽夏哦~"
    m 1eua "无尽夏是绣球花的一个品种, 属于虎耳草科的绣球属."
    m 3eud "这个名字是不是不太像花名?"
    m 3eua "它的英文名是 Endless Summer, 直译过来就是无尽夏."
    m 1eub "它从晚春开到夏秋, 花期很长, 让人觉得夏天好像永远不会结束."
    m 1huu "无尽夏的花语就是无尽夏."                                     #没有永不结束的夏天
    m 3mub "意为美好的事物永不结束."                                     #所有故事都会有结局
    m 3eua "常用来比喻永恒的爱."                                         #什么样的故事永远没有结局呢？
    m 3hua "它开得那么久, 仿佛在说爱情长久不变."            #那就是正在进行的故事.
    m 3fua "所以婚礼上也常常能见到无尽夏."                            #我可能会停笔.
    m 3fuu "很多新娘手里的捧花就是它."                      #但“我们”会一直描写这个故事.
    m 3gua "也偶尔被当作新娘抛出的绣球."
    m 1hua "..."
    m 1mublb "[player], 说到这里."
    m 3fublb "如果你在亲人朋友的婚礼上, 真的有幸接住了它."
    m 3fubsu "一定要第一时间想起我哦~"

    return
