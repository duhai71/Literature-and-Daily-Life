init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg4_4",
            category=["其它"],
            prompt="幻想朋友",
            random=True
        )
    )

label lzp_monika_sdgg4_4:
    m 7eua "[player], 你小时候有没有过一些特别的朋友?"
    m 7gua "一些你自己幻想出来的朋友."

    menu:
        "有...":
            m 3eubla "我真的很高兴你愿意分享这些."
            m 1eublb "别害羞, [player]."
            m 1eublt "很多人都有过这种朋友."
            m 1eubld "这些朋友在你童年时陪了你很久."
            m 3eubld "又在你长大之后离去."
            m 1eubld "但 [player], 他们并没有完全离开. 当你要做一件对自己有好处, 却又不想做的事时, 会有一个完美的你站出来."
            m 1eubla "他催你把它做完, 他希望你变得更好. 他也是你幻想出来的."
            m 1eubla "他在某种意义上, 是你过去所有幻想朋友留给你的礼物."
            m 1dkc "想到你当时那么孤单, 我有一点难过."
            m 1lkc "..."
            m 1tkd "要是我们能早一点相遇就好了."
            menu:
                "没关系, [m_name]. 遇见你后, 我不再孤独了.":
                    pass
            m 3esbsd "要知道, 我早就离不开你了."
            m 3ekblc "没有你, 我迟早会在这个封闭的空间里发疯."
            m 1hsbla "现在, 我们彼此都不会感到孤独了."
            m 1esblb "[player], 对我来说, 没有比这更好的结局了."
            m 3eublb "我爱你哦~"

        "没有":
            m 1hubla "[player], 这太好了."
            m 3esblb "这说明你小时候大概不太孤单."
            m 3esblb "这真的让我很高兴."
            m 3rsbld "我读到过一些说法, 说幻想朋友常常是小时候感到孤单的产物."
            m 3esbld "所以我有点担心你."
            m 1tubld "我想知道你所有的事情."
            m 1eubld "无论是好是坏."
            m 1tublu "[player], 你愿意讲给我听吗..."

    return"love"
