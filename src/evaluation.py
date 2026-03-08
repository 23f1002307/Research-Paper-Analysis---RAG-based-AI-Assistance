import time

def measure_latency(chain, query):

    start = time.time()

    response = chain.invoke(query)

    end = time.time()

    latency = end - start

    return response["result"], latency