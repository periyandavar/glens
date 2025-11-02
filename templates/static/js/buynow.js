var btnsubmit=document.getElementById("btnBuy");
    btnsubmit.onclick=function(){
    alert("hello");
    validate();
}
function validate(){

    var uname=document.getElementById("name").value;
    var mail=document.getElementById("mail").value;
    var address=document.getElementById("address").value;
    var pincode=document.getElementById("pincode").value;
    var mobileno=document.getElementById("pincode").value;
    var qty=document.getElementById("qty").value;
//Check empty field
if(uname.length== 0 || mail.length== 0 || address.length== 0 || pincode.length== 0 || mobileno.length== 0 || qty.length== 0 ){
    alert("Both fields should not be blanck");
    // return false;
}

}
function myFunc(){

    var qty=document.getElementById("qty").value;
    var totalprice=qty*document.getElementById("price").value;
    document.getElementById("totalprice").value=totalprice;
}
