init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg11_11",
            category=["社会"],
            prompt="俄罗斯方块",
            random=True
        )
    )

label lzp_monika_sdgg11_11:
    m 3eua "[player], 你一定玩过俄罗斯方块吧."
    m 4eua "方块一个个落下来."
    m 3eud "某一行被填满的时候, 那一行就会消掉."
    m 3eud "如果把这些形状不同的方块, 看成一个个的人."
    m 3euc "太想融进大家, 你可能会把自己弄丢."
    m 1eud "[player], 在生活中跟别人保持好关系很重要."
    m 1mud "但别为了这个, 把自己改得太多."
    m 1tublu "[player] 就是 [player]."
    menu:
        "[m_name] 也就是 [m_name]!":
            pass
    m 1hublp "呜..."
    m 1fublp "我的部员什么时候变得这么狡猾了?"
    menu:
        "嘿嘿嘿...":
            pass
    m 3efbld "[player], 你可真是个坏蛋."

    return
