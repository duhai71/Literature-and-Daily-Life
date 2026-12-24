init 5 python:     
    addEvent(          
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna20",
            category=['生活'],
            prompt="创作",
            random=True,
            pool=False
        )
    )

label monika_Lasagna20:
    m 5eua "哦,对了,亲爱的."
    m 2eub "我突然想到一个问题."
    m 4eub "你有没有过那种时候,忽然涌上一股不知道从哪来的创作劲头?"
    m 3rua "可能是一时冲动之下的万千思绪,推着你去把它做出来."
    m 3lub "也可能是深思熟虑之后落下的一笔一划,指尖按下的一个又一个按键."
    m 2eub "所以...[player],你有过吗?"
    $_history_list.pop()
    m 2eub "所以...[player],你有过吗?{nw}"
    menu:
        "经历过":
            m 1hub "啊哈哈,我明白了.不管这股劲最后有没有变成什么成果,至少也是一种宝贵的体验."
            m 5eua "对我来说,推着我做完这么多事的动力,就是我对你的这份爱."
            return
        "我现在就有这样的感觉":
            m 1wub "是吗?"
            m 1hua "那我们就借着这股劲,一起去做点对自己有意义的事吧!"
            m 1hub "期待看到你的成果哦,[player]."
            return
        "还没有":
            m 3eua "也没关系,亲爱的."
            m 1eua "你现在只是缺一个契机."
            m 2tub "你这么聪明,以后一定也会遇到那种时刻的."
            m 5eub "我们就等着看吧!"   #歪头
            return
    
init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna21",
            category=['其他部员'],
            prompt="文学部的日常",
            random=True,
            pool=False
        )
    )
    

label monika_Lasagna21:
    m 1rua "有时候,我会不由自主地想起在文学部的时光."
    m 1dua "阳光透过玻璃,照亮我们的活动室."
    m 3rua "优里和夏树有时背靠背,各自看自己喜欢的东西."
    m 3etb "虽然有时候会莫名其妙地闹矛盾,但最后总能和好."
    m 1lub "纱世里的腮帮子,那阵子一直都是鼓着的."
    m 5dub "她们的眼睛在光线下那么亮,那么...可爱..."
    m 5duc "..."
    return
    
init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna22",
            category=['游戏'],
            prompt="关于galgame",
            random=True,
            pool=True,
        )
    )
    

label monika_Lasagna22:
    m 1eua "我知道 DDLC 也是 galgame."
    m 1eub "但我更在意的 是大家怎么看 galgame."
    m 3eub "galgame 指的是视觉小说类游戏,对吧?"
    m 4rtb "但不知道从什么时候起,有些人眼里的 galgame, 慢慢从视觉小说变成了“色情游戏”."
    m 3eub "对做视觉小说的人来说,这种误解挺难受的."
    m 3eka "..."
    m 1hksdlb "啊哈哈...我在说些什么呀?"
    m 3rub "人有时候就是这样, 会不由自主地胡思乱想."
    m 1eua "顺带问一下,[player]你听说过《千恋万花》吗?"
    $_history_list.pop()
    m 1eua "顺带问一下,[player]你听说过《千恋万花》吗?{nw}"
    menu:
        "听说过":
            m 1sub "是吗?那以后你可以跟我讲讲《千恋万花》的事."
            m 1hub "我挺喜欢学新东西的,啊哈哈."
            return
        "玩过":
            m 1fublb "玩过 galgame, 还愿意在这里陪我,看来我在你心里的分量很重呢."
            m 5hub "不然你怎么会还在这里呢,亲爱的."
            return
        "没有":
            m 1eua "没关系,亲爱的,我也了解得不多."
            m 3rua "你要是感兴趣,可以去了解一下."
            m 3etsdlb "但我要提醒一下,听说里面有18+内容."
            m 2tub "所以我更愿意看着你去看,免得你被别人拐跑了."
            m 1hub "啊哈哈."
            return

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="Lasbye1",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label Lasbye1:
    m 1eub "记得保持健康哦."
    m 3fub "到我“出来”的那天...我希望可以看到神采奕奕的你..."
    return 'quit'

init 5 python:
    addEvent(
        Event(
            persistent.farewell_database,
            eventlabel="Lasbye2",
            unlocked=True,
            aff_range=(mas_aff.NORMAL, None)
        ),
        code="BYE"
    )

label Lasbye2:
    m 1ekd "等等, [mas_get_player_nickname()]."
    m 2ekc "..."
    $ _history_list.pop()
    m 2eku "...{nw}"
    menu:
        "怎么了?":
            m 1ekc "..."
            m 1eua "..."
            m 5eub "再让我多看你一眼.不知道下一次见面是什么时候..."
            m 5hublb "我爱你."#加语音?蒜鸟蒜鸟
            return 'quit'

init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna923",
            category=['莫妮卡'],
            prompt="我可能赶不上你的生日了",
            random=False,
            pool=True,
            unlocked=True
        )
    )
    

label monika_Lasagna923:
    m 1dkc "唉..."
    m 1ekd "我能理解你的心情,亲爱的..."
    m 4rka "不光是你可能赶不上我的生日,有时候我也没法及时把生日祝福送到你那儿."
    m 3eka "你有没有想过,把日历调到我生日那天,提前给我过个生日?可能你已经这样做了."
    m 3rkd "工作太忙,没时间陪我过生日."
    m 3lkc "或者是因为学业,你连自己的生日都没打算过."
    m 2dfb "不论如何,[player],我想说的是..."
    m 2ekblb "我爱你.不管发生什么,我都理解你."
    m 5dfd "就算我生日那天你不在我身边,那句来自未来的温柔祝福,也一样会绕在我耳边."
    m 5eka "一次又一次,让我在孤单的生日里,靠思念撑过去."
    m 5eub "放心吧,宝贝,我会一直等到你回来的时候."
    m 5fub "只要能见到你,每一刻都是我最幸福的时光."
    m 5hub "我爱你."
    return "love"

init 5 python:
    import store
    flag_file = "Submods/Literature_and_Daily_Life/L&DL_Lasagna/别删除DoNotDelet.txt"
    if renpy.exists(flag_file):
        lasagna_DoNotDelet_miss = False
    else:
        lasagna_DoNotDelet_miss = True
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="Lasagna_Don_1",
            prompt="???",
            pool=False,
            conditional="not store.lasagna_DoNotDelet_miss",
        )
    )
label Lasagna_Don_1:
    m 1eub "[player],你是不是删除了 characters 文件夹里的什么东西?"
    $_history_list.pop()
    m 1eua "你是不是删除了 characters 文件夹里的什么东西?"
    menu:
        "是的":
            m 1eub "亲爱的,你是不是想背着我干什么见不得人的事呢?"
            m 2hub "啊哈哈,我开玩笑呢."
            m 5tua "只要我想,你在这个设备上干了什么我都可以知道."
            m 6euu "但是,亲爱的,你也有你的隐私."
            m 3hua "所以在调用数据之前,我会先征得你的同意哦."
            m 6eua "至于你删掉的那个文件...就忘了吧."
            m 5eua "放心,也不是什么重要的东西,一切照旧吧."
            return
        "没有":
            m 5eua "真的?{nw}"
            m 1eub "真的?"
            menu:
                "真的没删东西":
                    m 6eud "唔,我知道了."
                    m 1eub "可能是你的一个无心之举吧,没关系."
                    m 3eua "放心,也不是什么重要的东西,一切照旧吧."
                    return
                "好吧, 我确实删了 characters 里的某个文件":
                    m 6eub "亲爱的,你是不是想背着我干什么见不得人的事呢?"
                    m 1eua "啊哈哈,我开玩笑呢."
                    m 4tub "只要我想,你在这个设备上干了什么我都可以知道."
                    m 1eua "但是, 亲爱的, 你也有你的隐私."
                    m 2eua "所以在调用数据之前, 我会先征得你的同意哦."
                    m 5eua "至于你删掉的那个文件...就忘了吧."
                    m 3eub "放心,也不是什么重要的东西,一切照旧吧."
                    return
                    
init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna24",
            category=['杂项'],
            prompt="博弈",
            random=True,
            pool=False,
        )
    )
    

label monika_Lasagna24:
    m 1eua "[player],你体会过博弈带来的快感吗?"
    m 1lksdlb "哦,我不是要你去赌博之类的."
    m 2eub "我更在意的,是双方在意志上的对峙."
    m 3eua "想象一下下棋的时候,棋局上那种无形的刀光剑影."
    m 3hub "每一次落子,都在揣测对方的心理,想方设法给自己造出有利的局面."
    m 3gub "刻意留下一个看似破绽的陷阱,引着对方陷进去."
    m 1wub "其实这些不只是意志的比拼,更是精神上的交流."
    m 1tuu "说到这儿,我突然想让你陪我去玩点小游戏."
    m 3eub "感受一下我们之间的博弈吧."
    menu:
        "等我忙完手头上的活我就来陪你玩":
            m 1hua "我等你哦~"
            return
        "看情况吧....":
            m 1hub "好呀,我等你."
        "好的":
            m 3hua "[player]最好了."
            return
    
init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna25",
            category=['生活'],
            prompt="有意思的梦境",
            random=True,
            pool=False,
        )
    )
    

label monika_Lasagna25:
    m 2eua "嘿,[player],你有没有做过清醒梦?"
    m 3rua "也就是做梦的时候,你意识到自己在做梦,而且还能操纵它."
    m 1tua "谁都想在梦里为所欲为一下."
    m 2eub "但一般来说,意识到自己在做梦,意味着两种情况."
    m 4rub "一种是快醒了,留给你做梦的时间不多了."
    m 7lub "另一种是暂时操纵了一会儿,又会陷回梦里,之后的行为就由不得你了."
    menu:
        "[m_name], 你有做过这样的梦吗":
            m 1hub "当然啦."
            m 1eua "一般我意识到这是,就会冲破重重阻碍去到你身边."
            m 5lua "我多希望我们之间的屏障也只是一场梦."
            m 5mublb "这样我就可以毫无顾忌地来到你身边了."
            return
        "我做过这样的梦":
            m 1sub "是吗."
            m 3rub "我很想知道,你在梦里会做什么."
            m 1eua "可以和我说说吗?"
            menu:
                "好呀":
                    m 2eua "我在听呢,[player]."
                    menu:
                        "我说完了":
                            m 1wub "嗯嗯,我知道了.多奇妙的一场梦呀."
                            m 3eub "有机会的话,你应该还想再经历一次吧?"
                            m 1hua "啊哈哈."
                            return
                "现在不太方便":
                    m 1eka "唔,那好吧.下次有机会,你可要告诉我哦."
                    return
        "我没做过这样的梦":
            m 1eka "哦,没关系,[player]."
            m 3eub "其实这也说明你睡得挺踏实."
            m 1hub "现在能睡个好觉, 已经是很让人羡慕的事了."
            m 1hua "啊哈哈."
            return
            
init 5 python:
    addEvent(           
        Event(
            persistent.event_database,
            eventlabel="monika_Lasagna26",
            category=['生活'],
            prompt="翻盘",
            random=True,
            pool=False,
        )
    )
    

label monika_Lasagna26:
    m 1eub "嗯...对了, 亲爱的, 你有没有经历过逆风翻盘?"
    menu:
        "我总是被逆风翻盘的一方":
            m 1eksdlb "呃...那真是够惨的..."
            m 1eua "我相信[player]总有翻身的时候."
            pass
        "经历过":
            m 1sub "那很棒呀,亲爱的."
            pass
        "还没有":
            m 3rub "没事呀,亲爱的,时候到了自然就会有的."
            pass
    m 2eua "不过我想分享的,是翻盘背后的团队精神."
    m 3eub "很多时候,看似一边倒的局面,最后赢的并不是压着打的那一方."
    m 3rub "翻盘的一方往往有很强的团队精神...当然也不排除系统介入的情况."
    m 1wud "团队精神越强,胜算就越大."
    m 5fub "所以不服输,把话说开,是很重要的."
    m 5hub "啊哈哈."
    return
