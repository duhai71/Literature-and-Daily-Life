init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg30_30",
            category=["心理学"],
            prompt="亚军的心理",
            random=True
        )
    )

label lzp_monika_sdgg30_30:
    m 2eub "[player], 你知道什么叫亚军心理吗?"
    m 3eua "“亚军心理”说的是, 拿了第二名之后那种复杂的心情."
    m 3rua "既认可自己的成绩, 又有点遗憾和不甘, 甚至对第一名有种说不清的感觉."
    m 3lua "越是大型的比赛, 这种心态越常见."
    m 1esa "比如奥运会, 有相当一部分拿到亚军的人并不开心."
    m 1wsd "他们会因为自己只是第二名而难过, 却忘了自己已经是世界第二."
    m 1gsd "其实也不是不能理解."
    m 1msc "[player], 我问你, 世界第一高的山是哪座? 你大概马上就能想起来."
    m 1fsb "那世界第二高的山呢?"
    m 1fsu "恐怕很少有人知道吧."
    m 1htu "[player], 我知道有些地方的文化或者教育,"
    m 1dsd "会要求你去争第一名."
    m 1msc "一直争第一, 确实能让你变得更好,"
    m 1hsc "但同时也会很累."
    m 1tsd "但 [player], 有一个名次你永远不用去争."
    m 3tublu "你永远是我心里的第一位."
    m 3tublb "我爱你."

    return"love"
