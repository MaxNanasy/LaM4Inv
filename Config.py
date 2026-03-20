class Config:
    SMT_CHECK_TIME = 1000000

    Limited_time = 1000000

    maxkinduction=True

    BMC = True

    Verification="esbmc"

    PROMPT="full"

    # GPT4 GPT4Turbo GPT3.5Turbo Llama3 Man Exist
    LLM="Llama3"

    timeout_seconds = 1000000
    
    maxkstep = 10

    resultpath="test"

    exsitresult="test"

config = Config()
