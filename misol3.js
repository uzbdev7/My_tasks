function son(n){
    sana = 0
    while(n >= 2){
        sana ++;
        n = n/2;
    }
    return sana;
}
n = +prompt("n ni kiriting:>>")
console.log(son(n))
