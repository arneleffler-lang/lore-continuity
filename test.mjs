import assert from 'node:assert/strict'
import {plan,guardedCall,handoff} from './lore.mjs'
const check=plan(10400,12000,3000)
assert.equal(check.remaining,1600)
assert.equal(check.allowed,false)
let calls=0
assert.throws(()=>guardedCall(10,20,11,()=>++calls))
assert.equal(calls,0)
assert.equal(guardedCall(10,20,10,()=>++calls),1)
for(const v of [true,'1',-1,0.1,null])assert.throws(()=>plan(v,100,10))
assert.ok(handoff('one','two','three',check).includes('1600 tokens remaining'))
