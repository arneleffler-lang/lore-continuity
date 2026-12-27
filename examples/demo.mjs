import {plan, handoff} from '../lore.mjs'
const check = plan(10400,12000,3000)
console.log(check)
if (!check.allowed) console.log(handoff('Prepare an invitation','Time confirmed','Revise the draft',check))
