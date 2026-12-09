class Solution {
public:

    string encode(vector<string>& strs) {
        if(strs.size() == 0) return "";
        string result;
        for(const string& st: strs){
            result.append(to_string(st.size()));
            result.push_back('#');
            result.append(st);
        }
        return result;

    }

    vector<string> decode(string s) {
        if(s.size() == 0) return {};
        vector<string> result;

        int i = 0;
        while(i < s.size()){
            int j = i;
            while(s[j] != '#'){
                j++;
            }
            int length = stoi(s.substr(i, j-i));

            i = j+1;
            j = i+length;
            result.push_back(s.substr(i, length));
            i = j;
        }

        return result;
    }
};
