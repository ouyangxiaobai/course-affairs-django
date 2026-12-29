const base = {
    get() {
        return {
            url : "http://localhost:8080/djangodx74b/",
            name: "djangodx74b",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "基于Python的教务系统设计与实现"
        } 
    }
}
export default base
