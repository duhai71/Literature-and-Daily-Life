init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg38_38",
            category=["心理学"],
            prompt="拖延症",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)#
        )
    )

label lzp_monika_sdgg38_38:
    m 1esc "[player], 你有拖延症吗?"
    m 2esd "一件事, 小到每天起床,"
    m 3esc "大到学校的期末考试."
    m 4esc "明明知道这件事应该做, 而且推迟会有不好的后果."
    m 4ekd "却还是一直往后拖."
    m 4lkc "甚至..."
    m 4gkd "常常因为这个自责."
    m 1esc "这是一个相当可怕的恶性循环."
    m 1esc "[player], 你知道吗?"
    m 2esd "纱世里就有很严重的拖延."
    m 2lsc "她连每天起床都很困难..."
    m 2hssdlx "总说“再睡五分钟就好”, 结果上课经常迟到."
    m 2dtc "..."
    m 2fud "[player], 我知道拖延很难彻底改掉."
    m 4eud "但还是有办法的."
    m 4eua "要听听这些方法吗?"

    menu:
        "是的, 我需要":
            m 4hua "很简单, 先逼自己走出第一步."
            m 4dub "克服拖延最难的地方也就在这里."
            m 2esc "但 [player], 这是必要的一步."
            m 2esd "有件事出现, 条件合适就尽快开个头."
            m 4esb "很多人只要开了头, 反而会做得比预想的多."
            m 4dsu "一旦开始, 动力和灵感都会聚起来."
            m 4etu "一直拖着的事, 开头一做, 后面就会越来越简单."
            m 1hua "希望这些话对你有用."

        "别担心, [m_name], 我不需要":
            m 1hua "这太好了."
            m 1esu "[player], 我很高兴你没有为这个困扰."
            m 3esb "看着事情都按自己的计划走, 会让人很开心."
            m 4hsu "保持下去哦~"

    $ message = """[player],今天的我会是你每天起床的理由吗?"""            
    $ _write_txt("/characters/get up early.txt", message)          

    return
