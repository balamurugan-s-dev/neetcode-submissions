class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) return false;

        unordered_map<char, int> mp1;
        unordered_map<char, int> mp2;

        for(int i = 0; i< s.size(); i++){
            // if (mp1.find(s[i])!=mp1.end()){
            //     mp1[s[i]]+=1;
            // }
            // else{
            //     mp1[s[i]]=1;
            // }
            // if(mp2.find(t[i])!=mp2.end()){
            //     mp2[t[i]]+=1;
            // }
            // else{
            //     mp2[t[i]]=1;
            // }
            mp1[s[i]]++;
            mp2[t[i]]++;
        }

        for(auto it : mp1){
            if(it.second != mp2[it.first]) return false;
        }

        return true;
    }
};
