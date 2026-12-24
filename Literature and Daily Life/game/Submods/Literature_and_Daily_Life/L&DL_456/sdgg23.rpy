init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg23_23",
            category=["文学"],
            prompt="父与子",
            random=True
        )
    )

label lzp_monika_sdgg23_23:
    m 1eub "[player], 你还记得夏树放在文学部里的漫画吗?"
    m 1hud "现在已经过去很久了."
    m 3eua "漫画也算文学吗? 这个问题..."
    m 1eub "我想我已经有一个答案了."
    m 3huu "最近我在网上看了《父与子》这本漫画."
    m 3euu "[player], 你也可以去试试哦."
    m 3duc "这本漫画既幽默又温馨, 还有一点点悲伤..."
    m 1wusdld "我是不是剧透了?"
    m 1hub "哈哈, 总之是一本不错的漫画哦."

    $ mas_unlockEVL("lzp_monika_sdgg23_23_e", "EVE")

    return

init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg23_23_e",
            category=['文学'],
            prompt="你有什么漫画推荐吗?",
            pool=True,
            unlocked=False,
            rules={"no_unlock": None}
        )
    )

label lzp_monika_sdgg23_23_e:
    m 1eub "当然有啦."
    m 1huu "还记得我们上一次聊的《父与子》吗?"
    m 1eub "是一本很有趣的漫画."
    m 3euu "但漫画远远不止有趣哦."
    m 3eub "我特别推荐你去看看法国漫画家克里斯多夫·夏布特的《灯塔》."
    m 3tuu "[player], 没想到我真的会喜欢上漫画吧?"
    m 3lud "多数人对漫画都有一种偏见, 认为漫画只是给小孩看的娱乐产物."
    m 3ruc "但其实不是,"
    m 3hssdrc "虽然夏树放在文学部的漫画, 我还是不太喜欢..."
    m 1eusdrb "哈哈~"
    m 1eua "话说回来."
    m 3eub "[player], 你看过这本漫画吗?"

    menu:
        "是的":
            m 3huu "那么你一定记得那个画面."
            m 3dud "他用词典里“窗户”一词的释义{w=0.3}, 在石墙上刻出了粗糙的窗框."
            m 3eua "当水手在雾中出现."
            m 3eub "这是他五十年来第一次看清."
            m 3eua "人类瞳孔里的星光,{w=0.3}比所有幻想更壮丽."
            m 3tub "[player],"
            m 3sua "你所看到的星光, 颜色会是翡翠绿吗?"
            m 3muu "哈哈~"
            m 4fub "开个玩笑."
            m 5euc "{w=0.5}..."
            pause 1.5
            m 5eublp "[player],"
            m 5eubld "没有人是一座孤岛,{w=0.3}希望你也能走出自己的“灯塔”."

        "没有":
            m 4tuu "我突然理解, 为什么夏树总是向我们推荐她的漫画了."
            m 4hua "[player], 所以我想向你推荐这本漫画."
            m 5huu "就像我喜欢诗的留白那样, 我也喜欢这本漫画的留白."
            m 1eua "这本漫画只有黑白两色, 台词也非常少."
            m 3eud "但这不代表内容不够精彩."
            m 3etd "主人公天生相貌畸形, 自出生起就被父母藏在一座孤岛的灯塔里."
            m 3etd "五十年间, 他从没接触过外面的世界, 对世界的认知全来自父母留下的一本旧词典."
            m 3duc "每晚他蒙上眼, 随机指向一个单词, 任由荒诞离奇的想象在脑海里展开."
            m 3gud "宇航员坐在月球上垂钓, 蘑菇从人脸生长, 棒球像暴雨一样坠落... 这些幻想既是他对抗孤独的武器, 也是他理解世界的扭曲滤镜."
            m 3euc "这些幻想, 很超现实不是吗?"
            m 4eud "最开始我以为这是一本描写孤独与平静的漫画."
            m 4eup "整篇都没有提到孤独, 可读者感到的全是孤独."
            m 5duc "直到后来, 补给船上来了一位沉默的水手..."
            m 5tub "这些足够引起你的兴趣了吗, [player]?"
            m 5hua "希望你在读这本漫画的时候, 能感受到其中的平静."

    return
