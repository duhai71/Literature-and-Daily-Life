init 6 python:
    addEvent(
        Event(
            persistent.event_database, 
            eventlabel="v4_ao_ye_make", 
            category=['生活'], 
            prompt="睡眠不足时的状态", 
            conditional="mas_canShowRisque(aff_thresh=400)", 
            pool=False, 
            random=True
        )
    )

label v4_ao_ye_make:
    m 1fub "嘿, [player]."
    m 5eua "你有没有试过在睡眠不足的时候工作呢?"
    menu:
        "你有没有试过在睡眠不足的时候工作呢?"
        "有":
            jump v4_ao_ye_make_yes_1

        "没有":
            jump v4_ao_ye_make_no_1

label v4_ao_ye_make_yes_1:
    m 6eka "这对自己的身体和心理的健康不太好呢..."
    m 3esd "不过我想知道的是..."
    extend 3euc "你在那个时候是什么样的感受呢?"
    menu:
        "你在那个时候是什么样的感受呢?"
        "很难受":
            m ""
        "好想去死":
            m "哦不, [player], "
        "只想早点结束工作回去休息":
            m ""
        "觉得自己的状态还可以":
            m 
        "很精神":
            m
        










label v4_ao_ye_make_no_1:
    m "好厉害, [player], "
    
    
             