function increment(txt_id)
{
  myid = "qty_"+txt_id;
  //We get reference of textbox
  myid = document.getElementById(myid);
  X = parseInt(myid,value);
  if (x<5)
  {
    myid.value = pareInt(myid.value)+1;

  }  
}

function decrement(txt_id)
{
  myid = "qty_"+txt_id;
  //We get reference of textbox
  myid = document.getElementById(myid);
  X = parseInt(myid,value);
  if (x<5)
  {
    myid.value = pareInt(myid.value)+1;
    
  }  
}