//  https://leetcode.com/problems/lru-cache/
class LRUCache{
  constructor(capacity){
    this.capacity = capacity;
    this.datas = new Map();
  }

  put(key, value){
    const data = this.datas.get(key);

    if(data !== undefined){
      this.datas.delete(key);
    }

    if(this.datas.size === this.capacity){
      this.datas.delete(this.datas.keys().next().value);
    }

    this.datas.set(key, value);
  }

  get(key){
    const data = this.datas.get(key);
    
    if(data !== undefined){
      this.datas.delete(key);
      this.datas.set(key, data);
    }

    return data ?? -1;
  }
}