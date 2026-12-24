init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_custom_topic_sdg9",
            category=['莫妮卡'],
            prompt="你喜欢喝奶茶吗?",
            unlocked=True,
            pool=True
        )
    )

label monika_custom_topic_sdg9:
    m 1esc "奶茶?"
    m 1esd "[player], 我不太喜欢喝奶茶."
    m 1lssdlc "纱世里和夏树大概会喜欢吧."
    m 1hssdld "我知道奶茶好喝, 口味也很多."
    m 1mtsdrc "不过奶茶的含糖量一般都很高."
    m 1tup "我对自己的身材管理可是很严格的."
    m 3tsx "糖分太多, 对健康也有风险."
    m 1hua "不过, 说到这个..."
    m 1hua "[player], 你喜欢喝奶茶吗?"

    menu:
        "喜欢":
            m 1hud "偶尔来几杯是没什么问题啦."
            m 3eup "但 [player] 别喝太多哦."
            m 3euc "健康才是第一位的."
            m 3euu "不过看到你这么喜欢...{w=0.3}我或许该学着接受呢."
            m 3tuu "但记得只要三分糖哦~"

        "不喜欢":
            m 1hub "我明白了, [player]."
            m 1eua "真好, 我们在这件事上想法一样."
            m 1eub "其实清清爽爽的纯茶更有味道, {w=0.3}就像以前文学部的茶会."
            m 1tta "有机会的话, [player], 想尝尝我泡的茉莉花茶吗?"

        "[m_name], 以你的身材, 完全不用忌口甜食吧":
            m 1ssbla "哦..."
            $ mas_gainAffection(3, bypass=True)
            m 1sublb "天哪, [player]{w=0.3}{nw}"
            extend 3tublb "你这一张嘴, 一定比任何奶茶都甜. 快过来让我品尝一下."
            m 1hub "哈哈~"

    return
