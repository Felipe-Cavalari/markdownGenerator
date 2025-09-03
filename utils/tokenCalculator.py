def calc_cost_by_1m_tokens(model, promptTokens, completionTokens):
    prices = {
        "gpt-5-2025-08-07": {
            "input": 1.25,      # $1.25 por 1M tokens de input
            "cached_input": 0.13, # $0.13 por 1M tokens de cached input
            "output": 10.00     # $10.00 por 1M tokens de output
        }
    }

    if model not in prices:
        print("O modelo usavo nessa chamada não foi precificado")

    price = prices[model]

    inputCost = (promptTokens / 1_000_000) * price["input"]
    outputCost = (completionTokens / 1_000_000) * price["output"]
    totalCost = inputCost + outputCost

    return totalCost