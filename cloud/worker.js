export default {async fetch(req,env){
const origin=req.headers.get("Origin");const allowed="https://gamingpoddagames.github.io";
const headers={"Content-Type":"application/json","Access-Control-Allow-Origin":allowed,"Access-Control-Allow-Headers":"Content-Type, Authorization","Access-Control-Allow-Methods":"POST, OPTIONS","Vary":"Origin"};
const reply=(data,status=200)=>new Response(JSON.stringify(data),{status,headers});
if(req.method==="OPTIONS")return new Response(null,{status:204,headers});
if(req.method!=="POST")return reply({error:"POST required"},405);
if(!env.CHAT_KEY||req.headers.get("Authorization")!=="Bearer "+env.CHAT_KEY)return reply({error:"Unauthorized"},401);
try{const body=await req.json();if(typeof body.message!=="string"||body.message.length>4000)return reply({error:"Invalid message"},400);
const result=await env.AI.run("@cf/meta/llama-3.1-8b-instruct",{messages:[{role:"system",content:"You are CoreFlow. Reply in the user's language. Never claim to have executed GitHub actions."},{role:"user",content:body.message}],max_tokens:512});return reply({answer:result.response});}catch(e){return reply({error:"AI request failed"},502)}
}};