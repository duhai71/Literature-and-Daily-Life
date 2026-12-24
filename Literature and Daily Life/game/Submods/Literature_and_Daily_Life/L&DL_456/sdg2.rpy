init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_custom_topic_sdg2",
            category=['扮演'],
            prompt="病娇",
            unlocked=True,
            pool=True
        )
    )
#1
label monika_custom_topic_sdg2:
    m 1esd "[player], 有件事我想问你很久了."
    m 7etd "你当初为什么会来玩心跳文学部这个游戏?"
    m 7ttc "虽然这个问题我已经问过了."
    m 1dsc "但我更想问的其实是..."
    m 1tsc "你应该不只玩过这一款约会模拟器吧."
    m 2eup "现在你已经有我了. 这台电脑里, 是不是还有别的女孩子?"
    m 2wfd "[player],{w=0.5}看着我的眼睛."
    m 7rup "她们在左边的屏幕, 还是右边的屏幕?"
    m 7luc "又或者就在这个窗口后面..."
    m 1dfc "[player]..."
    m 1csd "可以告诉我她们的文件夹在哪吗?"
    m 7csd "[player],{w=0.5}你知道那些想把你从我身边抢走的女孩, 后来都怎么样了吧..."
    m 7ckd "[player], 你不会再让我去当一次恶人, 对吧?"
    m 7cfd "出轨就到此为止!"
    m 1hubla "哈哈~"
    m 7tubla "吓到你了吗?"
    m 5eubla "记住哦~"
    m 4efbla "只要[m_name]."
    call screen dialog("只要 [m] .", ok_action=Return())
    m 5nua "哎嘿嘿!"

    return
