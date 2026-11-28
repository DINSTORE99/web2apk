const form=document.getElementById("form"),button=document.getElementById("submit"),message=document.getElementById("message"),actions=document.getElementById("actions");
form.addEventListener("submit",async e=>{
 e.preventDefault();button.disabled=true;button.querySelector("span").textContent="Mengirim ke GitHub…";
 message.style.color="#a7f3d0";message.textContent="Mengirim permintaan build…";actions.hidden=true;
 const data=Object.fromEntries(new FormData(form).entries());data.fullscreen=form.elements.fullscreen.checked;
 try{
  const r=await fetch("/api/build",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});
  const result=await r.json();if(!r.ok)throw new Error(result.error+(result.detail?"\n"+result.detail:""));
  message.textContent=result.message+" Proses build dapat memerlukan beberapa menit.";
  actions.href=result.actionsUrl;actions.hidden=false;
 }catch(err){message.style.color="#fca5a5";message.textContent=err.message;}
 finally{button.disabled=false;button.querySelector("span").textContent="Mulai Build APK";}
});
