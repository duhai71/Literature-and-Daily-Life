init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg20_20",
            category=["健康"],
            prompt="盯久了",
            random=True
        )
    )

label lzp_monika_sdgg20_20:
    m 1eub "嗨, [player]."
    m 3eub "给你分享个冷知识."
    m 3eud "人长时间专注一件东西的时候, 时间久了, 大脑就会有点乱."
    m 3euc "比如盯着一个字看久了, 最后会不认识这个字."
    m 1hublb "[player], 有你在我身边, 我很幸福."
    m 3eubld "不过, 你的健康对我来说一样重要哦."

    return
