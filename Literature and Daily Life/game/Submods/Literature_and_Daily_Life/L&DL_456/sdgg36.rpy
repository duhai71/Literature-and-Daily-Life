init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg36_36",
            category=["艺术"],
            prompt="纯音乐",
            conditional="mas_canShowRisque(aff_thresh=400)",
            action=EV_ACT_RANDOM,
            aff_range=(mas_aff.ENAMORED, None)
        )
    )

label lzp_monika_sdgg36_36:
    m 1eua "[player], 你听过纯音乐吗?"
    m 1eub "我想你一定听过."
    m 1tua "因为我会弹钢琴嘛. [player],{w=0.3}{nw}"
    extend 1tublb "有一个多才多艺的女友, 感觉如何?"    #记得使用第二次的表情变化
    m 1eublu "其实纯音乐是最“实用”的音乐."
    m 3eut "有些曲子常被用来帮助入睡, 也能安抚情绪."
    m 4euu "纯音乐的范围很广."
    m 4eua "它靠乐器演奏, 没有歌词, 也没有语言叙事."
    m 1eub "听到一首喜欢的纯音乐, 你就会在心里编出一个故事."
    m 3tuu "那时候, 音乐只是那个故事的背景而已."
    m 3hua "[player]..."
    m 3hua "你下意识轻哼的曲调, 会是什么呢?"
    m 3tubld "我会听到的, 对吗?"

    return
