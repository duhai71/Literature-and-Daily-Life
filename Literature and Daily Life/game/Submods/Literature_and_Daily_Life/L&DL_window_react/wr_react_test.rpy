init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_plants_vs_zombies_4", 
            category=[r"(?i)plants\s*vs?\.?\s*zombies"], 
            rules={
                "notif-group": "Window Reactions", 
                "skip alert": None, 
                "keep_idle_exp": None, 
                "skip_pause": None
            }, 
            show_in_idle=True
        ), 
        code="WRS"
    )

label mas_wrs_plants_vs_zombies_4:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "听说这里有个鸟头向日葵, [player].", 
            "别忘了种下植物来保护你的脑子哦, 啊哈哈~", 
            "你的草坪上有一只僵尸, [player]."
            "我们是不死族~"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_plants_vs_zombies_4')
    return

#"别忘了种下植物来保护你的脑子哦,  ahaha~", 
#            "你的草坪上有一只僵尸,  [player]?"

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_fnf_doki_doki_takeover", 
            category=[r"(?i)Friday\s*Night\s*Funkin.*Doki\s*Doki\s*Takeover"], 
            rules={
                "notif-group": "Window Reactions", 
                "skip alert": None, 
                "keep_idle_exp": None, 
                "skip_pause": None
            }, 
            show_in_idle=True
        ), 
        code="WRS"
    )

label mas_wrs_fnf_doki_doki_takeover:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "老实说, 我不喜欢Senpai这个形象, 无论哪方面, 他都比不上我的[player]", 
            "又有什么有趣的事要发生呢, [player]?", 
            "顿悟...", 
            "欢迎来到心跳歌唱部~"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_fnf_doki_doki_takeover')
    return