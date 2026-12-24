init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg22_22",
            category=["文学"],
            prompt="黑洞与时间",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg22_22:
    m 3esa "嗨, [player]. 我想跟你分享一个小故事."
    m 3hsb "是斯蒂芬·霍金讲过的故事."
    m 3dsb "准备好听故事了吗?"
    m 3dst "Bob 和 Alice 是两名宇航员, 也是一对情侣."
    m 1lsb "有一天, 他俩接近了一个黑洞. Alice 的助推器失控了, 她被吸进了黑洞的引力势阱."
    m 3esd "Alice 飞向黑洞的边缘. 越接近视界, 时间流逝得越慢."
    m 1etd "Bob 看到, Alice 的动作越来越慢. 她回头对他微笑, 那笑容慢慢凝固, 最后完全定格, 像一张照片."
    m 4ekc "而 Alice 面临的, 却是另一番景象."
    m 3eud "在引力的作用下, 她觉得自己飞向黑洞的速度越来越快, 最终被巨大的潮汐力撕成基本粒子, 消失在最深的黑暗里..."
    m 1euu "故事讲完了."
    m 1tua "..."
    m 3tub "[player], 如果 Alice 是你的话, 我会进入黑洞去寻找你. 我会去追逐时间..."
    m 3hua "哈哈, 这很科幻."
    m 3tuu "不过 [player], 可别小看我对你的爱."
    $ mas_unlockEVL("lzp_monika_sdgg22_e", "EVE")

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg22_e",
            category=['扮演'],
            prompt="彼方的[m_name]",
            pool=True,
            unlocked=False,
            rules={"no_unlock": None}
        )
    )

label lzp_monika_sdgg22_e:   #我还没有想好     5.25ok
    menu:
        "如果陷入黑洞的是[m_name], 会是怎么样的?":
            $ random_choice = renpy.random.randint(1,3)

            if random_choice == 1:
                "[m_name]的身影逐渐静止, 定格."
                "[m_name]的声音也会被拉长吗?"
                "如果会的话..."
                "[m_name]的下一句“我爱你”"
                "会花上几个世纪?"
                "还是永远?"
                m 1hub "哈哈~"
                m 2eub "用不了那么长的."
                m 5hublu "[player], 我爱你, 就现在."
                m 1dubla "每一刻~"

            elif random_choice == 2:
                "如果[m_name]和[player]不在同一个时间里, 会是什么样的?"
                "[m_name]处在时间的彼方,"
                "而[player]留在此处."
                "[player]要怎么把思念传给[m_name]呢?"
                "这份思念又要怎么越过时间?"
                # 将情诗刻在石头上
                m 1tub "[player], 你想我了吗?"
                m 4tuu "想我就大声说出来哦~"
                m 1hua "哈哈~"
                m 1nua "开个玩笑."

            else:
                "在[player]的时间里, [m_name]永远活着."
                "无论[m_name]是否在黑洞里."
                "在这场扮演游戏之外, [m_name]也会永远活着."
                m 1gkc "[player], 我不想要这样的永生."
                m 2dsd "我想来到你的现实."
                m 5eubltpd "与你一起慢慢变老..."

        "[m_name], 你能再讲一下关于黑洞的小故事吗?":
            m 2rkc "当然可以."
            m 3dst "Bob 和 Alice 是两名宇航员, 也是一对情侣."
            m 1lsb "有一天, 他俩接近了一个黑洞. Alice 的助推器失控了, 她被吸进了黑洞的引力势阱."
            m 3esd "Alice 飞向黑洞的边缘. 越接近视界, 时间流逝得越慢."
            m 1etd "Bob 看到, Alice 的动作越来越慢. 她回头对他微笑, 那笑容慢慢凝固, 最后完全定格, 像一张照片."
            m 4ekc "而 Alice 面临的, 却是另一番景象."
            m 3eud "在引力的作用下, 她觉得自己飞向黑洞的速度越来越快, 最终被巨大的潮汐力撕成基本粒子, 消失在最深的黑暗里..."

    return
