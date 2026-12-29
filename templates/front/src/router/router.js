import VueRouter from 'vue-router'

//引入组件
import Index from '../pages'
import Home from '../pages/home/home'
import Login from '../pages/login/login'
import Register from '../pages/register/register'
import Center from '../pages/center/center'
import Storeup from '../pages/storeup/list'
import News from '../pages/news/news-list'
import NewsDetail from '../pages/news/news-detail'
import xueshengList from '../pages/xuesheng/list'
import xueshengDetail from '../pages/xuesheng/detail'
import xueshengAdd from '../pages/xuesheng/add'
import jiaoshiList from '../pages/jiaoshi/list'
import jiaoshiDetail from '../pages/jiaoshi/detail'
import jiaoshiAdd from '../pages/jiaoshi/add'
import kechengleixingList from '../pages/kechengleixing/list'
import kechengleixingDetail from '../pages/kechengleixing/detail'
import kechengleixingAdd from '../pages/kechengleixing/add'
import kechengxinxiList from '../pages/kechengxinxi/list'
import kechengxinxiDetail from '../pages/kechengxinxi/detail'
import kechengxinxiAdd from '../pages/kechengxinxi/add'
import xuankexinxiList from '../pages/xuankexinxi/list'
import xuankexinxiDetail from '../pages/xuankexinxi/detail'
import xuankexinxiAdd from '../pages/xuankexinxi/add'
import tuikexinxiList from '../pages/tuikexinxi/list'
import tuikexinxiDetail from '../pages/tuikexinxi/detail'
import tuikexinxiAdd from '../pages/tuikexinxi/add'
import xueshengchengjiList from '../pages/xueshengchengji/list'
import xueshengchengjiDetail from '../pages/xueshengchengji/detail'
import xueshengchengjiAdd from '../pages/xueshengchengji/add'
import pingjiaoxinxiList from '../pages/pingjiaoxinxi/list'
import pingjiaoxinxiDetail from '../pages/pingjiaoxinxi/detail'
import pingjiaoxinxiAdd from '../pages/pingjiaoxinxi/add'
import banjikebiaoList from '../pages/banjikebiao/list'
import banjikebiaoDetail from '../pages/banjikebiao/detail'
import banjikebiaoAdd from '../pages/banjikebiao/add'
import jiaoshixinxiList from '../pages/jiaoshixinxi/list'
import jiaoshixinxiDetail from '../pages/jiaoshixinxi/detail'
import jiaoshixinxiAdd from '../pages/jiaoshixinxi/add'
import banjiList from '../pages/banji/list'
import banjiDetail from '../pages/banji/detail'
import banjiAdd from '../pages/banji/add'
import zhongkaotongzhiList from '../pages/zhongkaotongzhi/list'
import zhongkaotongzhiDetail from '../pages/zhongkaotongzhi/detail'
import zhongkaotongzhiAdd from '../pages/zhongkaotongzhi/add'
import zhongxiutongzhiList from '../pages/zhongxiutongzhi/list'
import zhongxiutongzhiDetail from '../pages/zhongxiutongzhi/detail'
import zhongxiutongzhiAdd from '../pages/zhongxiutongzhi/add'

const originalPush = VueRouter.prototype.push
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}

//配置路由
export default new VueRouter({
	routes:[
		{
      path: '/',
      redirect: '/index/home'
    },
		{
			path: '/index',
			component: Index,
			children:[
				{
					path: 'home',
					component: Home
				},
				{
					path: 'center',
					component: Center,
				},
				{
					path: 'storeup',
					component: Storeup
				},
				{
					path: 'news',
					component: News
				},
				{
					path: 'newsDetail',
					component: NewsDetail
				},
				{
					path: 'xuesheng',
					component: xueshengList
				},
				{
					path: 'xueshengDetail',
					component: xueshengDetail
				},
				{
					path: 'xueshengAdd',
					component: xueshengAdd
				},
				{
					path: 'jiaoshi',
					component: jiaoshiList
				},
				{
					path: 'jiaoshiDetail',
					component: jiaoshiDetail
				},
				{
					path: 'jiaoshiAdd',
					component: jiaoshiAdd
				},
				{
					path: 'kechengleixing',
					component: kechengleixingList
				},
				{
					path: 'kechengleixingDetail',
					component: kechengleixingDetail
				},
				{
					path: 'kechengleixingAdd',
					component: kechengleixingAdd
				},
				{
					path: 'kechengxinxi',
					component: kechengxinxiList
				},
				{
					path: 'kechengxinxiDetail',
					component: kechengxinxiDetail
				},
				{
					path: 'kechengxinxiAdd',
					component: kechengxinxiAdd
				},
				{
					path: 'xuankexinxi',
					component: xuankexinxiList
				},
				{
					path: 'xuankexinxiDetail',
					component: xuankexinxiDetail
				},
				{
					path: 'xuankexinxiAdd',
					component: xuankexinxiAdd
				},
				{
					path: 'tuikexinxi',
					component: tuikexinxiList
				},
				{
					path: 'tuikexinxiDetail',
					component: tuikexinxiDetail
				},
				{
					path: 'tuikexinxiAdd',
					component: tuikexinxiAdd
				},
				{
					path: 'xueshengchengji',
					component: xueshengchengjiList
				},
				{
					path: 'xueshengchengjiDetail',
					component: xueshengchengjiDetail
				},
				{
					path: 'xueshengchengjiAdd',
					component: xueshengchengjiAdd
				},
				{
					path: 'pingjiaoxinxi',
					component: pingjiaoxinxiList
				},
				{
					path: 'pingjiaoxinxiDetail',
					component: pingjiaoxinxiDetail
				},
				{
					path: 'pingjiaoxinxiAdd',
					component: pingjiaoxinxiAdd
				},
				{
					path: 'banjikebiao',
					component: banjikebiaoList
				},
				{
					path: 'banjikebiaoDetail',
					component: banjikebiaoDetail
				},
				{
					path: 'banjikebiaoAdd',
					component: banjikebiaoAdd
				},
				{
					path: 'jiaoshixinxi',
					component: jiaoshixinxiList
				},
				{
					path: 'jiaoshixinxiDetail',
					component: jiaoshixinxiDetail
				},
				{
					path: 'jiaoshixinxiAdd',
					component: jiaoshixinxiAdd
				},
				{
					path: 'banji',
					component: banjiList
				},
				{
					path: 'banjiDetail',
					component: banjiDetail
				},
				{
					path: 'banjiAdd',
					component: banjiAdd
				},
				{
					path: 'zhongkaotongzhi',
					component: zhongkaotongzhiList
				},
				{
					path: 'zhongkaotongzhiDetail',
					component: zhongkaotongzhiDetail
				},
				{
					path: 'zhongkaotongzhiAdd',
					component: zhongkaotongzhiAdd
				},
				{
					path: 'zhongxiutongzhi',
					component: zhongxiutongzhiList
				},
				{
					path: 'zhongxiutongzhiDetail',
					component: zhongxiutongzhiDetail
				},
				{
					path: 'zhongxiutongzhiAdd',
					component: zhongxiutongzhiAdd
				},
			]
		},
		{
			path: '/login',
			component: Login
		},
		{
			path: '/register',
			component: Register
		},
	]
})
