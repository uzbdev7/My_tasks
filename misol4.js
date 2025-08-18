// function factorial(n){
//     let natija = 1;
//     for(let i = 1; i<=n; i++){
//         natija *= i
//     }
//     return natija
// }
// alert(factorial(4))

function factorial(n){

    if(n == 0){
        return 1;
    }
    else{
        return n * factorial(n-1);
    }

}
alert(factorial(4))