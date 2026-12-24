"""紧密调用同一接口，观察运行组件的 50ms 限频。"""

import time

import thsdk
import pandas as pd


CALLS = 100
# 短于 50ms 限频窗口，使 SDK 无法在本次 deadline 内等待并自动重试，
# 从而把 rate_limited 和 retry_after_ms 暴露给示例。
TIMEOUT_SECONDS = 0.001

thsdk.auth()
# 先占用一次 account_permissions 的调用窗口；它只读取本地权限快照。
thsdk.account_permissions()

succeeded = 0
limited = 0
rate_limit_message = ""
events = []
for index in range(1, CALLS + 1):
    retry_after_ms = None
    started_at = time.perf_counter()
    try:
        thsdk.account_permissions(timeout=TIMEOUT_SECONDS)
    except thsdk.APIError as exc:
        if exc.code != "rate_limited":
            raise
        limited += 1
        status = "限频"
        retry_after_ms = exc.retry_after_ms
        rate_limit_message = exc.message
    else:
        succeeded += 1
        status = "成功"
    elapsed_ms = (time.perf_counter() - started_at) * 1000
    events.append({
        "次数": index,
        "状态": status,
        "耗时 (ms)": round(elapsed_ms, 3),
        "重试等待 (ms)": retry_after_ms,
    })

print(pd.DataFrame(events).to_string(index=False))
print({"总次数": CALLS, "成功": succeeded, "限频": limited, "限频消息": rate_limit_message})
