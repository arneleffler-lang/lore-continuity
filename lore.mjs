// Local pre-call policy. Only usageReport makes a network request.
function count(v) {
  if (!Number.isSafeInteger(v) || v < 0 || v > 1e9) throw RangeError('Expected an integer between 0 and 1,000,000,000')
  return v
}
export function plan(used, limit, nextTokens) {
  ;[used,limit,nextTokens].forEach(count)
  if (!limit || !nextTokens) throw RangeError('Limit and nextTokens must be positive')
  return {allowed: used + nextTokens <= limit, remaining: limit - used, forecast: used + nextTokens, limit}
}
export function guardedCall(used, limit, nextTokens, call) {
  if (!plan(used, limit, nextTokens).allowed) throw Error('Pause and hand off before the next request')
  return call()
}
export function handoff(goal, done, pending, check) {
  return ['Goal: '+goal, 'Done: '+done, 'Open: '+pending, 'Budget: '+check.remaining+' tokens remaining'].join('\n')
}
export async function usageReport(inputTokens, outputTokens, limit, nextTokens) {
  plan(count(inputTokens)+count(outputTokens), limit, nextTokens)
  const data = {task:'other', size:'small', budget_tokens:limit, next_tokens:nextTokens,
    calls:[{model:'unpriced', usage:{input_tokens:inputTokens,output_tokens:outputTokens}}]}
  const res = await fetch('https://portionpilot.de/api/v1/lore/tokens',{
    method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data),
    credentials:'omit',signal:AbortSignal.timeout(10000),redirect:'error'
  })
  if (!res.ok) throw Error('Usage check failed ('+res.status+')')
  return res.json()
}
