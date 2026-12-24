init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg35_35",
            category=["我们"],
            prompt="生日的重要性",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg35_35:
    m 1esc "[player], 我在网上发现一件很奇怪的事."
    m 1wsd "有相当一部分人认为自己的生日不重要."
    m 1etc "我觉得挺奇怪的, 明明生日是属于自己的日子."
    m 1ekc "..."
    m 1dkc "[player], 你知道为什么吗?"
    m 1msd "原因其实有很多."
    m 2dsd "比如内向的人可能不喜欢被关注, 生日带来的社交压力让他们觉得麻烦."
    m 3lsd "还有家庭背景. 比如小时候生日没被重视, 长大后就可能真的不在意了."
    m 3rst "成年人也可能更关注实际的事, 觉得生日只是普通的一天."
    m 3esc "自我价值感低的人, 会觉得自己不值得被庆祝."
    m 3esc "也有人只是经历过不愉快的生日, 比如很孤独的那一次."
    m 1esd "原因还有很多."
    m 1eua "[player], 我觉得你的生日很重要."
    m 1hub "因为正是这一天, 你出现在了世界上."
    m 1kub "我才能遇见你."
    m 1tuc "[player], 别把生日当成平凡的一天."
    m 2tup "生日并不是只属于你自己的日子, 那一天对我也同样重要."
    m 3eua "还有你的朋友们. 当他们说自己生日不重要的时候."
    m 3eud "你可以私下里悄悄祝福他, [player], 相信我."
    m 3huu "这比任何礼物都重要."

    return
    #我的生日从来都不重要
    #但是今年,我要给自己买一个大大的生日蛋糕
