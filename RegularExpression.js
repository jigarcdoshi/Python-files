var isMatch = function(s, p) {
    var arr = Array(p.length+1).fill('0').map(() => Array(s.length+1).fill('0'));
   // console.log(p);
    // console.log(s);
    arr[0][0] = '1';
    for (var i = 1; i < p.length+1; ++i)
    {
        if(p[i-1] === '*')
            arr[0][i] = arr[0][i-2];
    }
        
    for (var i = 1; i < p.length+1; ++i)
    {
        for(var j = 1; j < s.length+1; ++j)
        {
            if( s[i-1] == p[j-1])
                arr[i][j] = arr[i-1][j-1];
        }
    }
    
    console.log(arr);

    /*var i = s.length-1;
    var j = p.length-1;
    console.log(j);
    while(j>=0)
    {
        switch(p[j])
        {
            case '*':
                console.log(p[j]);
                break;
            case '.':
                console.log(p[j]);
                break;
            default:
                console.log(p[j]);
           
        }
        i--;
        j--;
    }*/
};

console.log(isMatch("xaabyc", "xa*b.c"));
console.log(isMatch("aab", "a*b*"));