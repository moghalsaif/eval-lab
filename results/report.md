| Run | Correct | 95% interval | Refused |
|---|---|---|---|
| gpt-4-1106-preview_oracle_reverse | 89.3% | 84.0% to 94.0% | 2 |
| gpt-4-1106-preview_oracle | 85.3% | 79.3% to 90.7% | 0 |
| gpt-4_oracle | 84.0% | 78.0% to 89.3% | 9 |
| gpt-4-1106-preview_inContext_reverse | 78.7% | 72.0% to 85.3% | 6 |
| gpt-4_oracle_reverse | 78.7% | 72.0% to 84.7% | 15 |
| claude-2_inContext_reverse | 76.0% | 69.3% to 82.7% | 4 |
| gpt-4-1106-preview_singleStore | 50.0% | 42.0% to 58.0% | 58 |
| gpt-4_singleStore | 42.0% | 34.0% to 50.0% | 71 |
| llama2_singleStore | 41.3% | 33.3% to 49.3% | 7 |
| claude-2_inContext | 37.3% | 30.0% to 45.3% | 3 |
| gpt-4-1106-preview_inContext | 24.7% | 18.0% to 31.3% | 59 |
| gpt-4-1106-preview_sharedStore | 19.3% | 13.3% to 26.0% | 101 |
| llama2_sharedStore | 19.3% | 13.3% to 26.0% | 17 |
| gpt-4_sharedStore | 16.7% | 11.3% to 22.7% | 112 |
| gpt-4-1106-preview_closedBook | 9.3% | 4.7% to 14.0% | 131 |
| gpt-4_closedBook | 4.7% | 1.3% to 8.7% | 142 |

| A vs B | Gap | p (exact McNemar) |
|---|---|---|
| gpt-4-1106-preview_oracle vs gpt-4_oracle | +1.3% | 0.791 |
| gpt-4-1106-preview_singleStore vs llama2_singleStore | +8.7% | 0.041 |
| gpt-4-1106-preview_inContext_reverse vs claude-2_inContext_reverse | +2.7% | 0.608 |

{
  "answers": 832,
  "agreement": 0.8377403846153846,
  "kappa": 0.660902328277461,
  "code_passed_human_failed": 14,
  "code_failed_human_passed": 121
}
