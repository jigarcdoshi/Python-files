import sys
class Solution(object):
    def findRepeatedDnaSequences(self, s):
        DNA = ""
        REPEATEDSEQ = {}
        res = []
        if len(s) < 10:
            return res
        for i in range(0,len(s)-10+1):
            DNA = s[i:i+10]
            if DNA in REPEATEDSEQ:
                 REPEATEDSEQ[DNA] +=1
                 res.append(DNA)
            else:
                REPEATEDSEQ[DNA] = 1
        return res

    def ishappynumber(self, n):
        d = {}
        while True:
            num=[]
            while n > 0:
                num.append(pow(n%10, 2))
                n=n//10
            if sum(num) == 1:
                return True
            else:
                n=sum(num)
                if n not in d.keys():
                    d[n] = sum(num) 
                else:
                    return False
            
    def countPrimes(self, n):
        if n < 2:
            return 0
        primeDict = {}
        nonPrimeDict = {}
        for i in range(2, n):
            if i in primeDict or i in nonPrimeDict:
                continue
            if i not in primeDict:
                primeDict[i] = i
                j = 2
                while i*j <= n:
                    nonPrimeDict[i*j] = i*j
                    j+=1
        count = 0
        for i in primeDict.keys():
            count+=1
        return count

    def isIsomorphic(self, s, t):
        if len(s)!=len(t):return False
        
        def encoding(X):
            dic={}
            encode=[]
            for i,x in enumerate(X):
                if x not in dic:
                    dic[x]=i
                encode.append(dic[x])
            return "".join(str(encode))
        
        return encoding(s)==encoding(t)

    def containsDuplicate(self, nums):
        if len(nums) <=1:
            return False
        d = {}
        for i in nums:
            if i in d.keys():
                return True
            else:
                d[i] = i
        return False        

    def containsNearbyDuplicate(self, nums, k, t):
        if not len(nums) or not k:
            return False
        for i in range(0,len(nums)):
            left = nums[i]
            for j in range(i+1, i+k+1):
                if j < len(nums) and abs(left-nums[j]) <= t:
                    return True
        return False

    def isNStraightHand(self, hand, W):
        if len(hand)% W != 0:
            return False
        parts = len(hand)//W 
        res = []
        d = {}
        for i in sorted(hand):
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        parts = []
        while len(d):
            j = sorted(d.keys())[0]
            if not d[j]:
                del d[j]
                continue
            w=[]
            while len(w) < W:
                if j+len(w) in d:
                    d[j+len(w)]-=1
                    w.append(j+len(w))
                else:
                    return False
            for i in range(len(w)-1):
                if w[i+1]-w[i] != 1:
                    return False
            parts.append(w)
        return True        

    def maxProduct(self, nums):
       
        if len(nums) == 1:
            return nums[0]
        curr_max = nums[0]
        curr_min = nums[0]
        final_max = nums[0]
        for i in range(1,len(nums)):
            temp = curr_max
            curr_max = max(curr_max*nums[i], curr_min*nums[i], nums[i])
            curr_min = min(temp*nums[i], curr_min*nums[i], nums[i])
            final_max = max(curr_max, final_max)
        return final_max

    
    def productExceptSelf(self, nums):
        nums = [4,5,1,8,2]
        leftproduct = []
        rightproduct = []
        product = 1
        for i in nums:
            leftproduct.append(product)
            product = product*i
        product = 1
        for i in reversed(nums):
            rightproduct.append(product)
            product = product*i

        rightproduct.reverse()
        final = []
        for i in range(len(leftproduct)):
            final.append(leftproduct[i]*rightproduct[i])
        return final

    def maximumProductof3(self, nums):
        product = 1
        output = []
        arr = [] 
        if len(nums) == 3:
            result = 1
            for x in nums: 
                result = result * x  
            return result
            # -984*-979 
            # 999 980 942    
        positives = []
        negatives = []
        # nums.sort()
        for i in nums:
            if i >= 0:
                if len(positives) < 3:
                    positives.append(i)
                else:
                    if i > positives[0]:
                        positives[0] = i
                positives.sort()
            elif i < 0:
                if len(negatives) < 2:
                    negatives.append(i)
                else:
                    if negatives[1] > i:
                        negatives[1] = i
                negatives.sort()
        if len(negatives) < 2:
            product = positives[2]*positives[1]*positives[0]
        elif len(positives) and len(positives)<3:
            product = positives.pop()*negatives[0]*negatives[1]
        else:
            product = positives[2]*max( positives[1]*positives[0], negatives[1]*negatives[0])
        print(product)


    def numSubarrayProductLessThanK(self, nums, k):
        if k < 1: 
            return 0
        left = 0
        product = 1
        result = 0
        for right, val in enumerate(nums):
            product = product*val
            while product >=k:
                product = product/nums[left]
                left +=1
            result += right - left + 1

        return result
            

    def subArraySum(self, nums, k):
        if not len(nums):
            return 0
        left = right = summ = 0
        result = 0
        for left, val in enumerate(nums):
            summ = 0
            for right in range(left,len(nums)):
                summ += nums[right]
                if summ == k:
                    result += 1

        return result


    def hindex(self, citations):
        citations.sort(reverse=True)
        for i, val in enumerate(citations):
            if len(citations[:i+1])>=val:
                return val 
            

    def wordPattern(self, pattern, string):
        dic = dict() 
        n = len(pattern)
        strs = string.split(" ")
        if n != len(strs): return False # if length is different, return false directly
        for i in range(n):
            char = pattern[i]
            if char in dic: 
                if dic[char] != strs[i]:
                    return False
            else:                
                if strs[i] in dic.values(): 
                    return False
                dic[char] = strs[i]
        return True


    def minWindow(self, s, t):
        if len(s) < len(t) or not len(s) or not(len(t)):
            return ""
        start = end = 0 
        res = ""
        MIN = sys.maxsize
        for start in range(len(s)):
            d = {}
            strs = ""
            if s[start] in t:
                for i in t:
                    if i in d:
                        d[i]+=1
                    else:
                        d[i]=1
                for end in range(start, len(s)):
                    if len(d) and s[end] in d:
                        d[s[end]]-=1
                        if d[s[end]] == 0:
                            del d[s[end]]
                    strs=strs+s[end]
                    if not len(d):
                        if len(strs) < MIN: 
                            res = strs
                            MIN = len(strs)           
                           
        return res

sol = Solution()
print(sol.minWindow(s = "ADOBECODEBANC", t = "ABC"))
print(sol.minWindow(s = "ab", t = "a"))
print(sol.minWindow("obzcopzocynyrsgsarijyxnkpnukkrvzuwdjldxndmnvevpgmxrmvfwkutwekrffnloyqnntbdohyfqndhzyoykiripdzwiojyoznbtogjyfpouuxvumtewmmnqnkadvzrvouqfbbdiqremqzgevkbhyoznacqwbhtrcjwfkzpdstpjswnpiqxjhywjanhdwavajrhwtwzlrqwmombxcaijzevbtcfsdcuovckoalcseaesmhrrizcjgxkbartdtotpsefsrjmvksqyahpijsrppdqpvmuocofuunonybjivbjviyftsyiicbzxnwnrmvlgkzticetyfcvqcbjvbufdxgcmesdqnowzpshuwcseenwjqhgsdlxatamysrohfnixfprdsljyyfhrnnjsagtuihuczilgvtfcjwgdhpbixlzmakebszxbhrdibpoxiwztshwczamwnninzmqrmpsviydkptjzpktksrortapgpxwojofxeasoyvyprjoguhqobehugwdvtzlenrcttuitsiijswpogicjolfxhiscjggzzissfcnxnvgftxvbfzkukqrtalvktdjsodmtgzqtuyaqvvrbuexgwqzwduixzrpnvegddyyywaquxjxrnuzlmyipuqotkghfkpknqinoidifnfyczzonxydtqroazxhjnrxfbmtlqcsfhshjrxwqvblovaouxwempdrrplefnxmwrwfjtebrfnfanvvmtbzjesctdgbsfnpxlwihalyiafincfcwgdfkvhebphtxukwgjgplrntsuchyjjuqozakiglangxkttsczhnswjksnuqwflmumpexxrznzwxurrysaokwxxqkrggytvsgkyfjrewrcvntomnoazmzycjrjrqemimyhriyxgrzcfuqtjhvjtuhwfzhwpljzajitrhryaqchnuawbxhxrpvyqcvhpggrpplhychyulijhkglinibedauhvdydkqszdbzfkzbvhldstocgydnbfjkcnkfxcyyfbzmmyojgzmasccaahpdnzproaxnexnkamwmkmwslksfpwirexxtymkmojztgmfhydvlqtddewjvsrmyqjrpycbmndhupmdqqabiuelacuvxnhxgtpvrtwfgzpcrbhhtikbcqpctlxszgpfbgcsbaaiapmtsucocmpecgixshrrnhyrpalralbccnxvjzjllarqhznzghswqsnfuyywmzbopyjyauknxddgdthlabjqtwxpxwljvoxkpjjpfvccyikbbrpdsyvlxscuoofkecwtnfkvcnzbxkeabtdusyhrqklhaqreupakxkfzxgawqfwsaboszvlshwzhosojjotgyagygguzntrouhiweuomqptfjjqsxlbylhwtpssdlltgubczxslqjgxuqnmpynnlwjgmebrpokxjnbiltvbebyytnnjlcwyzignmhedwqbfdepqakrelrdfesqrumptwwgifmmbepiktxavhuavlfaqxqhreznbvvlakzeoomykkzftthoemqwliednfsqcnbexbimrvkdhllcesrlhhjsspvfupxwdybablotibypmjutclgjurbmhztboqatrdwsomnxnmocvixxvfiqwmednahdqhxjkvcyhpxxdmzzuyyqdjibvmfkmonfxmohhshpkhmntnoplphqyprveyfsmsxjfosmicdsjrieeytpnbhlsziwxnpmgoxneqbnufhfwrjbqcsdfarybzwaplmxckkgclvwqdbpumsmqkswmjwnkuqbicykoisqwoootrdpdvcuiuswfqmrkctsgrevcxnyncmivsxbpbxzxpwchiwtkroqisnmrbmefbmatmdknaklpgpyqlsccgunaibsloyqpnsibwuowebomrmcegejozypjzjunjmeygozcjqbnrpakdermjcckartbcppmbtkhkmmtcngteigjnxxyzaibtdcwutkvpwezisskfaeljmxyjwykwglqlnofhycwuivdbnpintuyhtyqpwaoelgpbuwiuyeqhbvkqlsfgmeoheexbhnhutxvnvfjwlzfmvpcghiowocdsjcvqrdmkcizxnivbianfpsnzabxqecinhgfyjrjlbikrrgsbgfgyxtzzwwpayapfgueroncpxogouyrdgzdfucfrywtywjeefkvtzxlwmrniselyeodysirqflpduvibfdvedgcrzpzrunpadvawfsmmddqzaaahfxlifobffbyzqqbtlcpquedzjvykvarayfldvmkapjcfzfbmhscdwhciecsbdledspgpdtsteuafzbrjuvmsfrajtulwirzagiqjdiehefmfifocadxfuxrpsemavncdxuoaetjkavqicgndjkkfhbvbhjdcygfwcwyhpirrfjziqonbyxhibelinpllxsjzoiifscwzlyjdmwhnuovvugfhvquuleuzmehggdfubpzolgbhwyeqekzccuypaspozwuhbzbdqdtejuniuuyagackubauvriwneeqfhtwkocuipcelcfrcjcymcuktegiikyosumeioatfcxrheklookaqekljtvtdwhxsteajevpjviqzudnjnqbucnfvkybggaybebljwcstmktgnipdyrxbgewqczzkaxmeazpzbjsntltjwlmuclxirwytvxgvxscztryubtjweehapvxrguzzsatozzjytnamfyiitreyxmanhzeqwgpoikcjlokebksgkaqetverjegqgkicsyqcktmwjwakivtsxjwrgakphqincqrxqhzbcnxljzwturmsaklhnvyungjrxaonjqomdnxpnvihmwzphkyuhwqwdboabepmwgyatyrgtboiypxfavbjtrgwswyvcqhzwibpisydtmltbkydhznbsvxktyfxopwkxzbftzknnwipghuoijrbgqnzovxckvojvsqqraffwowfvqvfcmiicwitrhxdeombgesxexedlakitfovtydxunqnwqqdeeekiwjnwoshqcsljiicgobbbuqakjdonjawgjlezdnqhfdqnmsuavxdpnfzwipmspiabveaarshzwxmirgkmfncvtdrdvfxkpxlkdokxgtwcskmjryyymcthfnkasinihaunohkxaibtsqelockaefjmsuolebtnepauwmrxutspjwaxbmahsjtkfkxlnszribmeofbkyvbjscjtqjakuwvcgunvnonvqbbggfshauqsyznokqbhowjusypfnecffenojfvlblgzntqzlrgzprvhqnpfrrkzxznieiuivajivzijsqijigtatifmbplzqahuidegfoobpymkputzamzvweiyvvzlwihgmmmrcburbgbsdxrfjsbiylitghgcpqjbevvgypxcybubyoijijrhuzcdijfybqbfowlookqmlnplbxvjjosfqviygqyhgamuwzjklbyzopkrnhbywtfoqomweldmlrhjqswctubiknzzvcztyehouvnyiqnvkufaobehxhrjvtisxjlxoumipzjarwvbsaegdkpbsjmpevjbewzuqnfhoohhmdjgfpmjzdmtmykqvtucptwfidpwtwffzolffzqfdearclkyeecuzabjeqhxpmfodsvisnpxrqowdawheydfyhoexvcmihdlzavtqlshdhdgjzpozvvackebhgqppvcrvymljfvooauxcjnbejdivikcoaugxwzsulgfqdtefpehbrlhaoqxwcancuvbqutnfbuygoemditeagmcveatgaikwflozgdhkyfqmjcruyyuemwbqwxyyfiwnvlmbovlmccaoguieu", "cjgamyzjwxrgwedhsexosmswogckohesskteksqgrjonnrwhywxqkqmywqjlxnfrayykqotkzhxmbwvzstrcjfchvluvbaobymlrcgbbqaprwlsqglsrqvynitklvzmvlamqipryqjpmwhdcsxtkutyfoiqljfhxftnnjgmbpdplnuphuksoestuckgopnlwiyltezuwdmhsgzzajtrpnkkswsglhrjprxlvwftbtdtacvclotdcepuahcootzfkwqhtydwrgqrilwvbpadvpzwybmowluikmsfkvbebrxletigjjlealczoqnnejvowptikumnokysfjyoskvsxztnqhcwsamopfzablnrxokdxktrwqjvqfjimneenqvdxufahsshiemfofwlyiionrybfchuucxtyctixlpfrbngiltgtbwivujcyrwutwnuajcxwtfowuuefpnzqljnitpgkobfkqzkzdkwwpksjgzqvoplbzzjuqqgetlojnblslhpatjlzkbuathcuilqzdwfyhwkwxvpicgkxrxweaqevziriwhjzdqanmkljfatjifgaccefukavvsfrbqshhswtchfjkausgaukeapanswimbznstubmswqadckewemzbwdbogogcysfxhzreafwxxwczigwpuvqtathgkpkijqiqrzwugtr"))
# sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT")
# sol.ishappynumber(19)
# sol.ishappynumber(2)
# print(sol.countPrimes(10))
# print(sol.isIsomorphic(s = "paper", t = "title"))
# print(sol.containsNearbyDuplicate([2,2],3,0))
# print(sol.isNStraightHand([1,2,3,6,2,3,4,7,8] ,3))
# print(sol.maxProduct([2,-1,1,1]))
# print(sol.productExceptSelf([4,5,1,8,2]))
# print(sol.maximumProductof3([652,-516,-492,108,492,-20,-104,904,-681,-505,-616,-732,25,132,-657,40,566,-779,-676,566,52,-799,783,-639,-188,707,187,-879,901,803,719,577,771,-642,911,597,-670,710,30,-422,310,619,874,632,126,-657,-694,800,81,290,163,-835,-810,-839,-151,829,942,-343,-984,726,764,-751,-189,-169,386,-371,-105,-823,-594,-42,-627,369,-198,-72,-889,-572,-904,354,-546,-46,-422,855,980,815,494,169,700,-440,-322,820,999,904,887,-295,-633,-252,-979,-375,-837,590]))
# print(sol.subArraySum([-1,-1,1], 0))
# print(sol.hindex([3,0,6,1,5]))
# print(sol.wordPattern(pattern = "abc", string = "b c a"))