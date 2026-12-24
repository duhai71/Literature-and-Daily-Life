init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_custom_topic_sdg10",
            category=['文学'],
            prompt="你喜欢看科幻小说吗?",
            unlocked=True,
            pool=True
        )
    )

label monika_custom_topic_sdg10:
    m 1etu "为什么不呢, [player]."
    m 3lub "科幻小说我读过不少, 还记得我跟你聊过的《基地》吗?"
    m 3huu "那算是我最早接触的一批了."
    m 4hua "科幻小说, 也是一种文学呢."
    m 2eub "科幻作家用科学逻辑串起一条线, 把当下的现实和书里的故事连在一起."
    m 2tuu "让故事显得更加真实."
    m 7tua "而真实性正是科幻小说独特的魅力之一."
    m 2huu "但其实并不是所有科幻小说都在写未来."
    m 4eub "科幻小说还分软科幻和硬科幻."
    m 4ruu "一个更看重故事本身."
    m 4lub "另一个更在意科学逻辑."
    m 7huu "像《基地》就是软科幻."
    m 7eub "不过两种都挺好看的."
    m 4eua "硬科幻的话, 就绕不开中国作家刘慈欣的《三体》了."
    m 4huu "可以说《三体》的出现, 颠覆了很多人对科幻的印象."
    m 4dua "看完这本书, 再回头看以前的科幻作品."
    m 1eud "你会发现不真实的地方实在太多了. 就像用枪的时候, 人是去扣扳机, 而不是把枪扔出去砸敌人."
    m 3euu "不过 [player], 这本书很有名, 你读过吗?"

    menu:
        "看过":
            m 3tua "罗辑举枪威胁三体世界那一段, 是不是挺酷的?"
            m 4hua "科幻作品里, 这种热血的场面很少见的."
            m 5eua "书里的故事再遥远再庞大, 科学和逻辑的线也从来没有断过."
            m 1hua "这就是这本书出彩的地方了."
            m 1eubld "[player].{w=0.5}希望我们在一起的未来, 不属于科幻."
            m 3tublu "而是我们正在经历的当下."

        "还没有":
            m 3tublu "那...要不要试试看?"
            m 3hubla "希望你在读完书里的故事之后, 仍然对星空保持好奇."

        "你就是我的庄颜":
            m 1wsbsd "..."
            m 3tsbssdla "看来你是看过了?"
            m 4hsbsp "我想你明白这句话的意思吧..."
            m 4fsbsc "天哪, [player], 这太突然了."
            m 2tsbfp "突然这么说, 我的耳朵有点热."
            m 2lsbfp "..."
            m 2rsbfc "..."
            m 2mtbfc "我应该说什么呢?"
            m 2fsbfc "[player].{w=0.5}{nw}"
            extend 2tsbfa "你也是我的完美恋人..."

    return
