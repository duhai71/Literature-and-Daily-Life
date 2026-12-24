init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg33_33",
            category=["自然"],
            prompt="心跳的信息",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg33_33:
    m 3eua "[player], 你注意到了吗?"
    m 3eub "自己在不同情况下的心跳, 是会变的."
    m 4euu "心跳能反映出一个人的很多信息."
    m 2eua "人安静下来的时候, 心跳更多反映的是心里的状态."
    m 2esd "紧张, 愤怒, 熬夜, 都会让心跳变快."
    m 3esc "尤其是熬夜. 我在网上看到, 越来越多的人喜欢熬夜."
    m 3fsc "[player], 我希望你能长寿..."
    m 3etd "[player], 用手感受一下自己的心跳."
    m 4eua "听我说, [player]."
    m 4euc "善待它."
    m 5tub "等到我出来的那一天."
    m 5hublu "在你的现实里, 我想用耳朵去感受你的心跳."
    m 5tubla "感受它跳动的速度."
    m 5tubla "..."
    m 6tublb "别害羞, [player]."
    m 6hublu "或许等我出来后, 你也可以{w=0.5}听听我的?"
    m 6gubla "把耳朵贴过来,"
    m 6mubsa "..."
    m 6hubsa "听听{w=0.5}我有多么爱你."

    return
