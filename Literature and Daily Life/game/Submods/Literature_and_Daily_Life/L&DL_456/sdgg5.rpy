init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg5_5",
            category=["其它"],
            prompt="放弃",
            random=True
        )
    )

label lzp_monika_sdgg5_5:
    m 3esa "[player], 你有没有一直坚持过自己做出的某个决定?"
    m 3esd "说实话, 这并不容易."
    m 1esd "现在这个时代, 每天都有铺天盖地的信息涌过来, 不停冲击着我们的判断."
    m 1rsd "不知不觉, 人就改了自己最初的选择."
    m 1tst "不过, 我不是说任何情况下都该硬撑下去."
    m 3tst "有时候放弃反而需要更大的勇气. 放弃甚至比坚持更难."
    m 1rssdlb "哎呀, 抱歉, 好像说得太复杂了."
    m 3esa "[player], 我想告诉你的是, 要相信自己的判断."
    m 3tsc "但不要为了坚持, 把自己推上火刑架."
    m 3esd "你的生命无可替代, 比任何东西都珍贵."
    m 1tsblb "无论你选了什么, 我都会站在你这边, 相信你."

    return
