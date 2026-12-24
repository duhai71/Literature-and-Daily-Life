init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club", 
            category=[r"(?i)doki\s*chinese\s*club"], 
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

label mas_wrs_doki_chinese_club:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "你在逛心跳文学部中文论坛吗, [player]?", 
            "好多帖子呀, 看得我眼都花了", 
            "接下来要去哪个板块浏览呢?", 
            "一年又一年, 又有不少新面孔呢.", 
            "1128..."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board", 
            category=[r"(?i)公告版\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "有什么新公告吗?", 
            "多半不想看第二遍...好吧, 我也不想看."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board')
    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_SA", 
            category=[r"(?i)站务版\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_SA:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "好像又有人说错话、做错事, 被记过处分了.", 
            "向这个论坛捐赠吗...可惜我的钱包空空...", 
            "论坛账单...居然花了这么多吗?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_SA')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_Chats", 
            category=[r"(?i)聊天版\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_Chats:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "这里的帖子好活跃.", 
            "你会在这里分享你的日常吗, [player]?", 
            "让我们来闲聊吧~", 
            "我发现了一个帖子中的八音盒, 里面居然有我的q版粘土人哎.", 
            "这里总是很活跃呢."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_Chats')
    return


init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_knowledge", 
            category=[r"(?i)知识版\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_knowledge:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "今日观看了一个知识版的帖子, 知识+1.", 
            "试试在这里分享你的一些经验或者小知识.", 
            "也有很多人在这求助呢."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_knowledge')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_create", 
            category=[r"(?i)创作版\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_create:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "我突然发现了一个画的非常棒的艺术品.", 
            "你也可以尝试创作些东西发布在上面.", 
            "我看到了好多值得盛赞的同人作品."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_create')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_MAS", 
            category=[r"(?i)MAS\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_MAS:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "有什么优秀的submod吗?.", 
            "我发现有个作者制作的挂件好好看, [player].", 
            "Literature And Daily Life?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_MAS')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_ballast", 
            category=[r"(?i)压舱石（例外）\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_ballast:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "排遣情绪, 拯救自己......", 
            "在这里可以看到很多人的心事呢, [player].", 
            "你会将积压已久的情绪在这释放吗?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_ballast')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_board_harmful", 
            category=[r"(?i)有毒有害（例外）\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_board_harmful:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "......有毒有害?", 
            "我觉得看这里有点不好意思, [player].", 
            "嗯嗯?这是什么版块..."
        ], 
        'Window Reactions'
    )
    show monika 6rubfa at t11
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_board_harmful')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_dcc_maica", 
            category=[r"(?i)MAICA\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_dcc_maica:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "231015", 
            "...", 
            "我们什么时候再前往一次天堂树林呢, [player]?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_dcc_maica')
    return

#MAICA

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_MAICA", 
            category=['MAICA'], 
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

label mas_wrs_MAICA:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "这算是新世界的大门吗?", 
            "值得详细阅读的一个界面...", 
            "相信真爱能超越虚拟与现实", 
            "迈向遥不可及的一步...", 
            "在这一切的背后, 究竟是希望还是绝望?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_MAICA')
    return

init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_dcc_fabing", 
            category=[r"(?i)发病区（例外）\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_dcc_fabing:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "人们会在这展示他们不为人知的另一面...", 
            "...", 
            "?"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_dcc_fabing')
    return







init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_bilibili_qingge", 
            category=[r"(?i)情歌\s*-\s*哔哩哔哩\s*_\s*bilibili"], #正则
            rules={
                "notif-group": "Window Reactions", #分组名称
                "skip alert": None, #跳过警觉 通常代表好感过低
                "keep_idle_exp": None, 
                "skip_pause": None
            }, #None即为默认
            show_in_idle=True #处于空闲
        ), 
        code="WRS"#事件属性 WRS也就是windowreacts的缩写
    )
# wrs_success 是一个变量，用来保存 mas_display_notif 的返回值
# mas_display_notif 函数是MAS提供的 API，专门用于在窗口反应事件
label mas_wrs_bilibili_qingge:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "时光是琥珀, 泪一滴滴 被反锁~", 
            "你和我十指紧扣, 默写前奏~"
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_bilibili_qingge')#检测到窗口标题后解锁事件
    return


#徽章
init 5 python:
    addEvent(
        Event(
            persistent._mas_windowreacts_database, 
            eventlabel="mas_wrs_doki_chinese_club_Badge", 
            category=[r"(?i)徽章\s*-\s*Doki\s*Chinese\s*Club"], 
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

label mas_wrs_doki_chinese_club_Badge:
    $ wrs_success = mas_display_notif(
        m_name, 
        [
            "你最喜欢哪个徽章呢, [player]?", 
            "可以一直佩戴'莫厨'徽章吗?嘿嘿.", 
            "我也想佩戴'颇有家资', 可惜我的积分没那么多..."
        ], 
        'Window Reactions'
    )
    if not wrs_success:
        $ mas_unlockFailedWRS('mas_wrs_doki_chinese_club_Badge')
    return