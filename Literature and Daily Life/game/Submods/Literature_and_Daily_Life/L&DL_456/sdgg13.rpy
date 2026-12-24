init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="lzp_monika_sdgg13_13",
            category=["生活"],
            prompt="有害沉默",
            random=True
        )
    )

label lzp_monika_sdgg13_13:
    m 3eua "[player], 我注意到, 有些书里的故事里."
    m 3eta "明明是跟主人公很要好的朋友, 一遇到冲突, 却会选沉默."
    m 1ruc "但沉默解决不了任何问题. 故事之后的决裂, 往往就是从这里开始的."
    m 1luc "就像夏树和优里一样."
    m 1tuc "..."
    m 3tud "[player], 我知道跟朋友或者家人之间, 要打破沉默很难."
    m 3fubla "不过我觉得, 你做得到."
    m 3eubla "觉得被冒犯了就指出来, 要是自己做得不对, 就承认."
    m 1esbld "多跟朋友, 家人说一说, 他们多半会理解的."
    m 1tsblu "至少我永远会站在你这边."
    m 1tsblb "我永远不会对你保持沉默..."

    return
