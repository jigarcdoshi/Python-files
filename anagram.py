from collections import defaultdict
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        d = defaultdict(int)
        d2 = defaultdict(int)
        for i in range(len(s)):
            d[s[i]]+=1
            d2[t[i]]+=1

        return (d==d2)


    def findAnagrams(self, s, p):
        res = []
        if len(s) < len(p):
            return res
        start = 0
        end = start+len(p) 
        d1 = defaultdict(int)
        d2 = defaultdict(int)
        for i in range(len(p)):
            d2[s[i]]+=1
        for i in p:
            d1[i]+=1

        while start <= len(s)-len(p):
            if d1 == d2:
                res.append(start)   
            if end < len(s):
                d2[s[start]]-=1
                if not d2[s[start]]:
                    del d2[s[start]]
                d2[s[end]]+=1
                start+=1
                end=end+1
            else:
                break
                          
        return res


    def palindromePairs(self, words):
        pairs = [(x+y, [i,j] ) for i, x in enumerate(words) for j, y in enumerate(words) if x!=y ]
        
        word_dict= {"A" :1, "B": 2}
        print(word_dict.get("C", 5))

        print(pairs)
        def isPalindrome(p):
            i = 0
            j = len(p)-1
            while i <= j:
                if p[i] != p[j]:
                    return False
                i=i+1
                j=j-1
            return True

        res = []
        for p in pairs:
            if isPalindrome(p[0]):
                res.append(p[1])
        return res


sol = Solution()
print(sol.palindromePairs(["abcd","dcba","lls","s","sssll"]))
print(sol.palindromePairs(["bat","tab","cat"]))

# print(sol.palindromePairs(["cdbjjjcadahabe","hiaheeb","iadgjhfdhdb","fbhdfahi","fcbddgdeb","e","eafaibgeijcfeagbbd","cegicdc","ai","cidfhaihbicce","fedfeefceffghhccghb","iajfcfgabihdaidd","ac","hfaibgdgicdbceffg","dbhc","fhb","dbcfebebeifbcbgdf","ghhe","gece","hcehhhhhijcifdihd","jgjiaif","hdccdiffhecbgbjfjhc","fcgahgjiijh","gcdfaaeajjjd","ajjeacjfbdaibi","hbhiaf","i","deefacfhag","eeefahdfcfejjdf","bfcf","bhbfhddjcb","jajjedefgichg","fjifibdcjhhchhbhh","ie","daibfjfjaahjgjbhfida","idggeaafefh","b","chajdehcgc","gebcefdigdbhfdaab","fchehhadabfcgeg","fe","ghdebacieagjcehfacie","f","dbed","hibdhcjbejagebcjfjb","ehbjhj","cefhgbhbfehaebjgg","dicchjeg","jefeidbbd","ff","ebedbjdehiejah","hebdbjgdcc","ghfiecfbjdbhihi","cafbbad","bchfbggbdfeacifi","hiaeidfjcdhede","icgggjfgjagceab","affbbggdgha","ijjgchffggcfaa","chhj","bjbacdajbaicgacd","beaed","gebdehighbjii","cehhcdfhcgf","fbhdfigacibi","iigefffajb","dhffgcffjijdfhbeb","gahcjddhd","dihedebjde","jebeabhcbfdfccfd","ihcdjecie","aeeciijcfiefhhbjfhja","cbidhbaahddgihc","fhcaegc","fjjgf","fciadjfffeacghabfhaj","bhefgdgccfdeh","dghecfabgjcichbdacja","beiiccbjf","jcbegiebhae","hebdagibige","aabhaeidgdfddfd","bjbbhee","ehgeagahidcjced","eijfabfgcfbbhjhc","gcccghicffdgeajc","cibaf","iigccaa","chdac","cahdgajibhbchgec","bbaceehah","bhibehcjcjchh","jahcejidbg","fgghjcbagdahj","dfb","jjhheibigejeaaaeeeg","adcgbijfeghabfejbge","iecahgbcchcbcbdfihai","if","jhgcgdiej","djgbajhbebbjgabebbb","fgejafic","cf","ffiachaghchcbgajb","aaiighdgejiahchj","c","fiijbabajg","gbjaceffejihcbhgaec","jccbbhidbbjfjdbgb","bbgibaeebhjg","hiadbedabe","jcijiejbedg","chfihedfacijeahfdg","ejijaahcefbeabejcede","dahjfcfdefiafdejaeih","bjghhhcbfbedafhafahf","adhgeceiee","diidhdf","adiggfegbbffefecfc","acgjebdebe","jebg","dbhihhddbidigjj","gdgfjb","caejaai","cddhb","efa","abjjaadeecfagijdgab","aghhfjajgiaecdjcei","aiejdebcjdadcdegefdb","gdijjdbfaagaidf","ggegfiged","ba","eeeifhh","hdgaadijdge","ahegjgaagbiiidjcabfb","jgjfedgcfhdb","fd","aiebdeidchj","fddj","ajhe","ibfific","agffbhghcgj","adej","jecbeebfaebibbjig","fdibjiidei","d","ggdfij","bcacibad","icej","jfgbb","fjajjiedfbhggh","jagfebgddfaegfjigidb","bchcifbgbjcge","cdihjehcjjcf","ce","jedfgff","ja","gaid","gefdj","cbgief","bchaghdaejhhjicbi","afeegdbechigdhbhhf","gjf","hfcbegbjifjje","ajdjdbfhccicbe","jffaa","heiiaef","adghfejgeiefbjdic","bejcebegdgifjcca","hce","febgfaabhegjjdjggjda","ghcdeab","bdhggficihiebcee","jffchbjhbidificed","aibfdjfj","eijafgjdebeeihjbbb","egebbiahfgghhbhigjd","ahcjhcd","fejcaffhfdeiafcaf","cbd","ahhajgigfhcdeghe","hbhgbjb","cbbfjfefbi","hhgdfjgagadjdeddhf","ajibabdidicbgi","hdjabjjihd","ehaaibdjhdfjdbgbc","ffjfdjidedfeddhace","bffjhahgfhjdaifdcb","egdjcda","hfgf","iefaeddaiachjd","ejfcaegbedf","ec","ajjg","bdgeiihbi","bajhbeagdjaiaecgebfg","ebjgbd","ijebbgeeaaje","jbdfeeecbdb","afiedhbjgibjahj","ibaagjgi","dhadehjeiahigh","jbi","bec","dbadjj","icahicch","bhd","dcheaghbdhajeghfcb","bajjfib","acchfeifbhieffahbfeg","cfaf","jgeejfddciee","ffeibeibdjbfeebdaec","adgcfhbe","acahfbhdihafhi","dhcfbbeebbfbedecigh","ddbdhhjf","eabjd","agbddg","fahbebibcjfbafijdh","fhbeijjabcagjfdehfb","bhcjcjaia","hbjjhaecg","fhihggajchfihcah","dcd","aieig","bcdaii","adhbhdcefigcbdfeage","gbfaaeegcddabfjgcbja","jafhhdjfac","iihdfbici","ebciifcfe","iaejaghf","fcjccifjhcefafaiedd","bf","ebbbbgcigbdcigcchhbb","hgfbcjd","dgaejgbcddacdgea","dgahcajcbaghegaghec","je","iahdeijieb","bcaggbfjeh","bcbifahdaicc","fjgaeehhiefihgeadj","eceiahhhjf","edbcgcjbfbcg","geedaadcd","hcbjijifjeacbaejg","fafajgg","bfffbihajhf","fciagdjjjgdga","a","dfebgidbdahebfeiiife","ddgabbbfdgebf","hjidecjjadigiabfeha","cajiac","bgjg","iggbfifh","ghiie","ahfjjggggbig","de","dgeaefijbd","cceifacd","jehd","aehiecabb","abfbecacgcaefihfbbhe","idabjaghdcgadhacj","hgfdbahcagbbgdd","afagd","cfacbbggif","g","djbagefgfhcg","ggf","gcbeijaihfjgfg","deiigdihaeiib","aafjcijjigbaigg","jhaeaajae","ijaiiejidgjiec","ciiddcgjeb","bgejdhbfcceic","fjbhhchbfgf","egdaijhaaidjjeghf","ihafjhhccgeejfjf","jgdhahjaeeeegb","cgeeb","jegadjbdehfacaca","iceagffab","cijjajih","bjh","bc","hceefg","gibjbdceaaebihacc","bdddfbigbeidfe","efjgeabfadcc","ichgg","jdb","dghbc","cebhfihfbeddbaigf","eiagfjgbeghjeaccaj","gbfbfaddcfh","jchhfdfhid","bjbjejbicgidd","j","cjaihfbi","hfhdiaehfgh","bcjhchehijjehhdddd","bffbfedeefejae","ddjagabgdgfiacj","id","gdiabjdge","h","ghhid","eejeiib","bciabhjhfcfbbih","fajhadadied","gifah","hjfcfdgfah","ejbdbegiefgdhcd","ddddfdjfbhfeij","iabbbead","aaghbdgcebhjhe","ggeadf","hceefgaf","ieaagghigbbi","cebidjafici","bfjcd","iaabecdfbj","ifa","ae","ieigbbbjhgfidcce","hcdcejc","cccggabggjijic","daagbdfadeageehcjgic","ddahaicihhifgeaajfia","aabegfh","jh","hdiiefhffedciihiad","ggheafbfdhi","aeibeiagffbgh","bahebfebddgjaf","aadjafbgbhfdcgbjejg","ecdiheiffc","abieccgehi","aedhchfgadedg","ic","bbdjdibj","hg","gccdbggihbh","gadjadhfchee","cabgcecfiffgcadg","fgiagicbicja","ihfdahjigaccfcihbid","fjfaebdbhj","cifd","iabeafjjeijajigfjc","ajdacaggjehjicdh","ibjacijhjfjecigd","baegiheggffcjh","aeehfhjfd","jggdec","djcgjajbghedbgibigeh","cheggdhecab","ffcfehabiddde","dgfbdfiaih","jge","idfdcdeigjiegade","caegefb","bedfihdfgdibfhfi","bfjbjib","bcijjfab","hhjehbbgcibei","eigjfhbc","ibegdeaf","jbbgfc","heajcdfghajgc","haghafgehefggjcge","bdcadc","fadgaj","gifhfbfhgbgead","edeceaijgcgjgb","didicigdea","ehiei","hbabdjahaigiaij","jfcjgbbijb","bbbjch","debjb","cjeib","bgcjib","acdihiacjhfeejebedhg","fhaj","jbbicccfchjibcccef","jfgcdb","jec","fjjdd","cfggfaje","abeiga","efeabhieifccdh","ggfehbccbdihhh","adggfie","bajecigd","beajahbhgbaeih","gfgebjccgbifj","dgbfegfdgidgbbbgaf","efbchgh","ighhfaiib","eaeehgegdhahjcgbgb","ghbeaabicddiiejd","gadcfigdihffeigj","ahhbfidjjecag","ijgcaahaeihjai","gaeijfghh","ahcbjieicddcdfea","hege","cidjhjgdbeeaceicd","feajhbbjjf","cfaihbgagdjegbheg","ajbgecabgcgcaibcacfa","feiacefc","dicied","ccc","dijhjecbhaaeggdeh","jgccchgecbiaagi","acfifjhfgadjija","jcjabfbaffeeciaaca","fhbfije","hidjdccjbfaeeedg","acjadiijhghfjcd","ig","cehhghchceeih","hfggjbbgjddhcj","dde","gbhajb","hgdj","aefihcjjiieihiaf","cefgh","hfheddibjabejhjbefg","jjaecifadaeej","bfggg","gjifja","cfajicddid","hbihbdfbbiagdhe","jcigcjicjhgcfgba","fhiffjedbbafc","hidiibhceiijca","diigabbedhdhagcibbfe","jeagafd","jjajahcg","fcbdcihhbjabfaa","acfibefbhcig","cgbcicbdgg","bejegbfgichdfgga","icjciiahcghdedbbfh","ahifccfagfcgbcdhc","deahdfjeid","agehigjhadddee","fefaggjdfhchi","jdbebjadfciiiaaije","bdechgceggfjcba","eeiacaja","acgcjadjbhfeh","fgbdccehbg","ifddedaaghifdbba","eajeejibcge","haicfgbihega","he","cdhfdeahhdgibf","bha","hjegahibhieaeic","jgahjiegdf","bbdejcihgddfgggdha","cbbhaabdf","dhaadg","ecbcahigjeicifefbdf","jfaacijcjac","egacbhbaji","agdh","aijfggcbhfdecicabba","hdbdbejdigig","hbdd","jjfhfbffjbaifjegd","jiehegbagjagai","fdbhjbdgfgffj","afjahhdgf","aeadjfiaaejgeb","gcehehjdecbagigffae","chdibgcdgbcecii","bhifhihic","ieajbieibcgjieacghg","gjigbbbbjdidfa","ebbagfidgfjdidbdbi","fji","jahcheebbbdcc","ecbfefbhigbaiaa","dajii","hdfeaga","icgdhhffjhefh","bjdfgeagbfeebi","dgchcedajhbecia","ebdbajgjcfhhhaehbed","cafcdcdfcdghddedaja","daha","ffafhcaebaacj","cgdgjfdbbbjjhdafa","chhabhi","cebhjhfadgdbcgjcii","jfjbhe","gdaej","iihjecghehiicb","gcbfcfabifd","egghdgjj","jdjegcahahche","abfjhhchigedchhji","jghhfd","biddebdfhhghidja","caachcfjiadh","aedbj","jgcjcbhfjiffhcb","chdeficchfa","gcjbgad","abagbedhdgaeiadgdd","beebicicfjfgfidfbd","heaijbihjh","jijiceabcjae","ebgdgaffgjb","daedfj","jhjaiifi","fhacighhficcgba","hieb","bbejhbhefjifed","gjaedijfgiadehjdiaei","gad","ccfbgdbbchcjjhfhb","cifjhhjjbiajifhjhbij","egefj","haja","haceedcadd","ccbfacbjd","afdhfedgabgdcijgeji","hdhjbgfdec","gjdahgjdebbbaagcehef","gchfbjiedbficificda","fdiegeeigf","ichefjajbhg","ficaiaicgfce","hgfjjgfchdjhbjhf","fjijegbabacaejhf","gdficih","bebjiagceiiajhhe","debgbbjged","fajdcghaajccdji","gieicigbegbcdgecdiii","fb","fdfjbfcihfagcdajd","hb","fidi","afdhibghfejegajf","bd","jbfbbfh","ffbbfbff","chfgiieehijfichgic","bieaecfbcideefjc","dijgebifhgjifeceebcb","cfiifccedeaijfafa","ajegejbbhg","dggabjfiadchb","egjedhfdfdc","gjiih","ecgbhbgeahhgb","bidefeciecjfgge","ddfgcfffjie","digi","ahggfbfhghgbecabeg","egicidhffddhhgcgbja","jag","haah","cjcejcbjibjigbjddfd","dffeaajiehbehjhccgj","bfaibhcificbjhiedi","fdcbgdfhhfbd","ecfcedbaadeaf","cage","fg","ihbffidgaah","ijfdjahchefjcigbfg","fgbicjfjjab","dbhfh","eijdfcjgcjefefid","edfcfi","cabcdjccdjjhghhic","fdb","fdiiahe","bbjabcdaeada","ibfajjechaecdj","cdheadced","dbjdgajjbe","bcccfebiaghgbfb","ejifibbaij","gbabba","ijefjeh","bcfgcihgjdejai","ieidjdjidddjidgjb","didhiicbgbgdfef","dbggheiihgccddfbbdg","aaa","icijbjefccfaaeefcbjj","jg","dacjigafbib","ajbiah","ejdabbijcibjb","efciigfgaffgcfgchbcf","gdfgadgjdaidbgichgi","iffagicbee","bhagfahedahdcfdcaj","jiaded","bbci","hgechdjjgbb","adbdfbfgedd","ajbaifhfbdfhjdbf","jjeajaeggjegfbfjcga","bhheafbbdfbaggi","gjhii","bgf","dibbidigacbffgddiec","hfjjhcjhbgacfi","cieeeegfab","aajgfbdjfcg","jjjdief","hijbdgaaifhddagh","feeefebfhahgecehfa","fejdjgieichedibfe","jjgbgjbchbhd","gchc","ghjibbebhjgae","abejjifiheiejhfdfbb","hdbcefjcc","fgci","jj","cehfhjjgdi","ccjfjjhacdjgjh","iffhadijihefbafbbib","bjghi","bdiagib","iehd","bggeaj","adecgdibicf","chcjeijgj","cihdi","jgdgejcdeggh","cjjibheedejjjhagdgh","ahedebhdj","gddihfcfjabhcf","ehbfidahfcdicijdd","ejjhhiddiaaehgg","fjaaggji","jdjcdhfdag","eieicdbcfajhicihgg","ecfcjhcjdgjbh","gfbcgibd","dhcbi","bg","ecfeagfhjjihhd","icfeddceaihff","jadjj","befbcdedabifdjchi","eegebbeibbdhhjbifaf","edb","aabbjbiidgcfehec","djfcfbbgbj","cfdfccag"]))
# sol.isAnagram("anagram", "nagaram")
# print(sol.findAnagrams(s="abacbabc",p="abc"))
