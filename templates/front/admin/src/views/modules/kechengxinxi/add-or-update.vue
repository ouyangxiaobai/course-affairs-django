<template>
	<div class="addEdit-block" :style='{"padding":"0 0 150px","flexWrap":"wrap","background":"none","display":"flex"}' style="width: 100%;">
		<el-form
			:style='{"padding":"30px 40px","boxShadow":"0 0px 0px #999","borderRadius":"6px","flexWrap":"wrap","background":"none","display":"flex","justifyContent":"space-between"}'
			class="add-update-preview"
			ref="ruleForm"
			:model="ruleForm"
			:rules="rules"
			label-width="150px"
		>
			<template >
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="课程名称" prop="kechengmingcheng">
					<el-input v-model="ruleForm.kechengmingcheng" placeholder="课程名称" clearable  :readonly="ro.kechengmingcheng"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="课程名称" prop="kechengmingcheng">
					<el-input v-model="ruleForm.kechengmingcheng" placeholder="课程名称" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="upload" v-if="type!='info' && !ro.fengmian" label="封面" prop="fengmian">
					<file-upload
						tip="点击上传封面"
						action="file/upload"
						:limit="3"
						:multiple="true"
						:fileUrls="ruleForm.fengmian?ruleForm.fengmian:''"
						@change="fengmianUploadChange"
					></file-upload>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="upload" v-else-if="ruleForm.fengmian" label="封面" prop="fengmian">
					<img v-if="ruleForm.fengmian.substring(0,4)=='http'" class="upload-img" style="margin-right:20px;" v-bind:key="index" :src="ruleForm.fengmian.split(',')[0]" width="100" height="100">
					<img v-else class="upload-img" style="margin-right:20px;" v-bind:key="index" v-for="(item,index) in ruleForm.fengmian.split(',')" :src="$base.url+item" width="100" height="100">
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="select" v-if="type!='info'"  label="课程类型" prop="kechengleixing">
					<el-select :disabled="ro.kechengleixing" v-model="ruleForm.kechengleixing" placeholder="请选择课程类型" >
						<el-option
							v-for="(item,index) in kechengleixingOptions"
							v-bind:key="index"
							:label="item"
							:value="item">
						</el-option>
					</el-select>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="课程类型" prop="kechengleixing">
					<el-input v-model="ruleForm.kechengleixing"
						placeholder="课程类型" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="学时" prop="xueshi">
					<el-input v-model="ruleForm.xueshi" placeholder="学时" clearable  :readonly="ro.xueshi"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="学时" prop="xueshi">
					<el-input v-model="ruleForm.xueshi" placeholder="学时" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="学分" prop="xuefen">
					<el-input v-model="ruleForm.xuefen" placeholder="学分" clearable  :readonly="ro.xuefen"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="学分" prop="xuefen">
					<el-input v-model="ruleForm.xuefen" placeholder="学分" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="上课时间" prop="shangkeshijian">
					<el-input v-model="ruleForm.shangkeshijian" placeholder="上课时间" clearable  :readonly="ro.shangkeshijian"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="上课时间" prop="shangkeshijian">
					<el-input v-model="ruleForm.shangkeshijian" placeholder="上课时间" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="date" v-if="type!='info'" label="开课时间" prop="kaikeshijian">
					<el-date-picker
						format="yyyy 年 MM 月 dd 日"
						value-format="yyyy-MM-dd"
						v-model="ruleForm.kaikeshijian" 
						type="date"
						:readonly="ro.kaikeshijian"
						placeholder="开课时间"
					></el-date-picker> 
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-else-if="ruleForm.kaikeshijian" label="开课时间" prop="kaikeshijian">
					<el-input v-model="ruleForm.kaikeshijian" placeholder="开课时间" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="date" v-if="type!='info'" label="结束日期" prop="jieshuriqi">
					<el-date-picker
						format="yyyy 年 MM 月 dd 日"
						value-format="yyyy-MM-dd"
						v-model="ruleForm.jieshuriqi" 
						type="date"
						:readonly="ro.jieshuriqi"
						placeholder="结束日期"
					></el-date-picker> 
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-else-if="ruleForm.jieshuriqi" label="结束日期" prop="jieshuriqi">
					<el-input v-model="ruleForm.jieshuriqi" placeholder="结束日期" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="考核方式" prop="kaohefangshi">
					<el-input v-model="ruleForm.kaohefangshi" placeholder="考核方式" clearable  :readonly="ro.kaohefangshi"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="考核方式" prop="kaohefangshi">
					<el-input v-model="ruleForm.kaohefangshi" placeholder="考核方式" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="人数" prop="renshu">
					<el-input v-model="ruleForm.renshu" placeholder="人数" clearable  :readonly="ro.renshu"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="人数" prop="renshu">
					<el-input v-model="ruleForm.renshu" placeholder="人数" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="教师工号" prop="jiaoshigonghao">
					<el-input v-model="ruleForm.jiaoshigonghao" placeholder="教师工号" clearable  :readonly="ro.jiaoshigonghao"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="教师工号" prop="jiaoshigonghao">
					<el-input v-model="ruleForm.jiaoshigonghao" placeholder="教师工号" readonly></el-input>
				</el-form-item>
			</template>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="textarea" v-if="type!='info'" label="课程内容" prop="kechengneirong">
					<el-input
					  style="min-width: 200px; max-width: 600px;"
					  type="textarea"
					  :rows="8"
					  placeholder="课程内容"
					  v-model="ruleForm.kechengneirong" >
					</el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else-if="ruleForm.kechengneirong" label="课程内容" prop="kechengneirong">
					<span :style='{"fontSize":"14px","lineHeight":"40px","color":"#333","fontWeight":"500","display":"inline-block"}'>{{ruleForm.kechengneirong}}</span>
				</el-form-item>
			<el-form-item :style='{"width":"100%","padding":"0","margin":"0 auto","background":"none"}' class="btn">
				<el-button :style='{"border":"0px solid #40ecde","cursor":"pointer","padding":"0 20px 0 40px","boxShadow":"0px 16px 9px -12px #aaa","margin":"20px 40px 20px 0","color":"#fff","minWidth":"120px","outline":"none","borderRadius":"30px","background":"url(http://codegen.caihongy.cn/20221217/0cb63d12eb8d487794e06c3108a1c2a5.png) no-repeat 20px,url(http://codegen.caihongy.cn/20230216/2c1fb97797fd42e09314530b7fa1741b.png) no-repeat right top / auto 100%,url(http://codegen.caihongy.cn/20230216/6ca151989b0e4f55aaabc92d42185ce4.png) no-repeat left top / auto 100%,url(http://codegen.caihongy.cn/20230216/9ba02f20bbdf4c2f86452cd87de5601b.png) repeat-x left top / auto 100%","width":"auto","lineHeight":"44px","fontSize":"14px","height":"44px"}'  v-if="type!='info'" type="primary" class="btn-success" @click="onSubmit">提交</el-button>
				<el-button :style='{"border":"0px solid #999","cursor":"pointer","padding":"0 20px 0 40px","boxShadow":"0px 16px 9px -12px #aaa","margin":"0","color":"#fff","minWidth":"120px","outline":"none","borderRadius":"30px","background":"url(http://codegen.caihongy.cn/20221217/0cb63d12eb8d487794e06c3108a1c2a5.png) no-repeat 20px,url(http://codegen.caihongy.cn/20230216/e0d89aff1d5a46a9aa29a10d05cf7639.png) no-repeat right top / auto 100%,url(http://codegen.caihongy.cn/20230216/b7d7b3b1faee4194975557d185cbd6fb.png) no-repeat left top / auto 100%,url(http://codegen.caihongy.cn/20230216/d4ea8e6a3afd442e9e13656c5440f402.png) repeat-x left top / auto 100%","width":"auto","lineHeight":"44px","fontSize":"14px","height":"44px"}' v-if="type!='info'" class="btn-close" @click="back()">取消</el-button>
				<el-button :style='{"border":"0px solid #999","cursor":"pointer","padding":"0 20px 0 40px","boxShadow":"0px 16px 9px -12px #aaa","margin":"0","color":"#fff","minWidth":"120px","outline":"none","borderRadius":"30px","background":"url(http://codegen.caihongy.cn/20221217/0cb63d12eb8d487794e06c3108a1c2a5.png) no-repeat 20px,url(http://codegen.caihongy.cn/20230216/e0d89aff1d5a46a9aa29a10d05cf7639.png) no-repeat right top / auto 100%,url(http://codegen.caihongy.cn/20230216/b7d7b3b1faee4194975557d185cbd6fb.png) no-repeat left top / auto 100%,url(http://codegen.caihongy.cn/20230216/d4ea8e6a3afd442e9e13656c5440f402.png) repeat-x left top / auto 100%","width":"auto","lineHeight":"44px","fontSize":"14px","height":"44px"}' v-if="type=='info'" class="btn-close" @click="back()">返回</el-button>
			</el-form-item>
		</el-form>
    

  </div>
</template>
<script>
// 数字，邮件，手机，url，身份证校验
import { isNumber,isIntNumer,isEmail,isPhone, isMobile,isURL,checkIdCard } from "@/utils/validate";
export default {
	data() {
		let self = this
		var validateIdCard = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!checkIdCard(value)) {
				callback(new Error("请输入正确的身份证号码"));
			} else {
				callback();
			}
		};
		var validateUrl = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isURL(value)) {
				callback(new Error("请输入正确的URL地址"));
			} else {
				callback();
			}
		};
		var validateMobile = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isMobile(value)) {
				callback(new Error("请输入正确的手机号码"));
			} else {
				callback();
			}
		};
		var validatePhone = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isPhone(value)) {
				callback(new Error("请输入正确的电话号码"));
			} else {
				callback();
			}
		};
		var validateEmail = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isEmail(value)) {
				callback(new Error("请输入正确的邮箱地址"));
			} else {
				callback();
			}
		};
		var validateNumber = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isNumber(value)) {
				callback(new Error("请输入数字"));
			} else {
				callback();
			}
		};
		var validateIntNumber = (rule, value, callback) => {
			if(!value){
				callback();
			} else if (!isIntNumer(value)) {
				callback(new Error("请输入整数"));
			} else {
				callback();
			}
		};
		return {
			id: '',
			type: '',
			
			
			ro:{
				kechengmingcheng : false,
				fengmian : false,
				kechengleixing : false,
				xueshi : false,
				xuefen : false,
				shangkeshijian : false,
				kaikeshijian : false,
				jieshuriqi : false,
				kechengneirong : false,
				kaohefangshi : false,
				renshu : false,
				jiaoshigonghao : false,
				clicktime : false,
				clicknum : false,
			},
			
			
			ruleForm: {
				kechengmingcheng: '',
				fengmian: '',
				kechengleixing: '',
				xueshi: '',
				xuefen: '',
				shangkeshijian: '',
				kaikeshijian: '',
				jieshuriqi: '',
				kechengneirong: '',
				kaohefangshi: '',
				renshu: '',
				jiaoshigonghao: '',
				clicktime: '',
			},
		
			kechengleixingOptions: [],

			
			rules: {
				kechengmingcheng: [
					{ required: true, message: '课程名称不能为空', trigger: 'blur' },
				],
				fengmian: [
				],
				kechengleixing: [
					{ required: true, message: '课程类型不能为空', trigger: 'blur' },
				],
				xueshi: [
				],
				xuefen: [
				],
				shangkeshijian: [
				],
				kaikeshijian: [
				],
				jieshuriqi: [
				],
				kechengneirong: [
				],
				kaohefangshi: [
				],
				renshu: [
					{ validator: validateIntNumber, trigger: 'blur' },
				],
				jiaoshigonghao: [
				],
				clicktime: [
				],
				clicknum: [
					{ validator: validateIntNumber, trigger: 'blur' },
				],
			}
		};
	},
	props: ["parent"],
	computed: {



	},
    components: {
    },
	created() {
	},
	methods: {
		
		// 下载
		download(file){
			window.open(`${file}`)
		},
		// 初始化
		init(id,type) {
			if (id) {
				this.id = id;
				this.type = type;
			}
			if(this.type=='info'||this.type=='else'){
				this.info(id);
			}else if(this.type=='logistics'){
				this.logistics=false;
				this.info(id);
			}else if(this.type=='cross'){
				var obj = this.$storage.getObj('crossObj');
				for (var o in obj){
						if(o=='kechengmingcheng'){
							this.ruleForm.kechengmingcheng = obj[o];
							this.ro.kechengmingcheng = true;
							continue;
						}
						if(o=='fengmian'){
							this.ruleForm.fengmian = obj[o];
							this.ro.fengmian = true;
							continue;
						}
						if(o=='kechengleixing'){
							this.ruleForm.kechengleixing = obj[o];
							this.ro.kechengleixing = true;
							continue;
						}
						if(o=='xueshi'){
							this.ruleForm.xueshi = obj[o];
							this.ro.xueshi = true;
							continue;
						}
						if(o=='xuefen'){
							this.ruleForm.xuefen = obj[o];
							this.ro.xuefen = true;
							continue;
						}
						if(o=='shangkeshijian'){
							this.ruleForm.shangkeshijian = obj[o];
							this.ro.shangkeshijian = true;
							continue;
						}
						if(o=='kaikeshijian'){
							this.ruleForm.kaikeshijian = obj[o];
							this.ro.kaikeshijian = true;
							continue;
						}
						if(o=='jieshuriqi'){
							this.ruleForm.jieshuriqi = obj[o];
							this.ro.jieshuriqi = true;
							continue;
						}
						if(o=='kechengneirong'){
							this.ruleForm.kechengneirong = obj[o];
							this.ro.kechengneirong = true;
							continue;
						}
						if(o=='kaohefangshi'){
							this.ruleForm.kaohefangshi = obj[o];
							this.ro.kaohefangshi = true;
							continue;
						}
						if(o=='renshu'){
							this.ruleForm.renshu = obj[o];
							this.ro.renshu = true;
							continue;
						}
						if(o=='jiaoshigonghao'){
							this.ruleForm.jiaoshigonghao = obj[o];
							this.ro.jiaoshigonghao = true;
							continue;
						}
						if(o=='clicktime'){
							this.ruleForm.clicktime = obj[o];
							this.ro.clicktime = true;
							continue;
						}
						if(o=='clicknum'){
							this.ruleForm.clicknum = obj[o];
							this.ro.clicknum = true;
							continue;
						}
				}
				














			}
			
			
			// 获取用户信息
			this.$http({
				url: `${this.$storage.get('sessionTable')}/session`,
				method: "get"
			}).then(({ data }) => {
				if (data && data.code === 0) {
					
					var json = data.data;
					if(((json.jiaoshigonghao!=''&&json.jiaoshigonghao) || json.jiaoshigonghao==0) && this.$storage.get("role")!="管理员"){
						this.ruleForm.jiaoshigonghao = json.jiaoshigonghao
						this.ro.jiaoshigonghao = true;
					}
				} else {
					this.$message.error(data.msg);
				}
			});
			
            this.$http({
				url: `option/kechengleixing/kechengleixing`,
				method: "get"
            }).then(({ data }) => {
				if (data && data.code === 0) {
					this.kechengleixingOptions = data.data;
				} else {
					this.$message.error(data.msg);
				}
            });
			
		},
    // 多级联动参数

    info(id) {
      this.$http({
        url: `kechengxinxi/info/${id}`,
        method: "get"
      }).then(({ data }) => {
        if (data && data.code === 0) {
        this.ruleForm = data.data;
        //解决前台上传图片后台不显示的问题
        let reg=new RegExp('../../../upload','g')//g代表全部
        } else {
          this.$message.error(data.msg);
        }
      });
    },


    // 提交
    onSubmit() {




	if(this.ruleForm.fengmian!=null) {
		this.ruleForm.fengmian = this.ruleForm.fengmian.replace(new RegExp(this.$base.url,"g"),"");
	}

























var objcross = this.$storage.getObj('crossObj');

      //更新跨表属性
       var crossuserid;
       var crossrefid;
       var crossoptnum;
       if(this.type=='cross'){
                var statusColumnName = this.$storage.get('statusColumnName');
                var statusColumnValue = this.$storage.get('statusColumnValue');
                if(statusColumnName!='') {
                        var obj = this.$storage.getObj('crossObj');
                       if(statusColumnName && !statusColumnName.startsWith("[")) {
                               for (var o in obj){
                                 if(o==statusColumnName){
                                   obj[o] = statusColumnValue;
                                 }
                               }
                               var table = this.$storage.get('crossTable');
                             this.$http({
                                 url: `${table}/update`,
                                 method: "post",
                                 data: obj
                               }).then(({ data }) => {});
                       } else {
                               crossuserid=this.$storage.get('userid');
                               crossrefid=obj['id'];
                               crossoptnum=this.$storage.get('statusColumnName');
                               crossoptnum=crossoptnum.replace(/\[/,"").replace(/\]/,"");
                        }
                }
        }
       this.$refs["ruleForm"].validate(valid => {
         if (valid) {
		 if(crossrefid && crossuserid) {
			 this.ruleForm.crossuserid = crossuserid;
			 this.ruleForm.crossrefid = crossrefid;
			let params = { 
				page: 1, 
				limit: 10, 
				crossuserid:this.ruleForm.crossuserid,
				crossrefid:this.ruleForm.crossrefid,
			} 
			this.$http({ 
				url: "kechengxinxi/page", 
				method: "get", 
				params: params 
			}).then(({ 
				data 
			}) => { 
				if (data && data.code === 0) { 
				       if(data.data.total>=crossoptnum) {
					     this.$message.error(this.$storage.get('tips'));
					       return false;
				       } else {
					 this.$http({
					   url: `kechengxinxi/${!this.ruleForm.id ? "save" : "update"}`,
					   method: "post",
					   data: this.ruleForm
					 }).then(({ data }) => {
					   if (data && data.code === 0) {
					     this.$message({
					       message: "操作成功",
					       type: "success",
					       duration: 1500,
					       onClose: () => {
						 this.parent.showFlag = true;
						 this.parent.addOrUpdateFlag = false;
						 this.parent.kechengxinxiCrossAddOrUpdateFlag = false;
						 this.parent.search();
						 this.parent.contentStyleChange();
					       }
					     });
					   } else {
					     this.$message.error(data.msg);
					   }
					 });

				       }
				} else { 
				} 
			});
		 } else {
			 this.$http({
			   url: `kechengxinxi/${!this.ruleForm.id ? "save" : "update"}`,
			   method: "post",
			   data: this.ruleForm
			 }).then(({ data }) => {
			   if (data && data.code === 0) {
			     this.$message({
			       message: "操作成功",
			       type: "success",
			       duration: 1500,
			       onClose: () => {
				 this.parent.showFlag = true;
				 this.parent.addOrUpdateFlag = false;
				 this.parent.kechengxinxiCrossAddOrUpdateFlag = false;
				 this.parent.search();
				 this.parent.contentStyleChange();
			       }
			     });
			   } else {
			     this.$message.error(data.msg);
			   }
			 });
		 }
         }
       });
    },
    // 获取uuid
    getUUID () {
      return new Date().getTime();
    },
    // 返回
    back() {
      this.parent.showFlag = true;
      this.parent.addOrUpdateFlag = false;
      this.parent.kechengxinxiCrossAddOrUpdateFlag = false;
      this.parent.contentStyleChange();
    },
    fengmianUploadChange(fileUrls) {
	    this.ruleForm.fengmian = fileUrls;
    },
  }
};
</script>
<style lang="scss" scoped>
	.amap-wrapper {
		width: 100%;
		height: 500px;
	}
	
	.search-box {
		position: absolute;
	}
	
	.el-date-editor.el-input {
		width: auto;
	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__label {
	  	  padding: 0 10px 0 0;
	  	  text-shadow: 0 1px 10px #fff;
	  	  color: #666;
	  	  background: none;
	  	  display: inline-block;
	  	  width: 150px;
	  	  font-size: 14px;
	  	  line-height: 40px;
	  	  text-align: right;
	  	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__content {
	  margin-left: 150px;
	}
	
	.add-update-preview .el-input /deep/ .el-input__inner {
	  	  border: 1px solid #eee;
	  	  border-radius: 0px;
	  	  padding: 0 12px;
	  	  box-shadow: 0 0 0px #4b681d;
	  	  outline: none;
	  	  color: #666;
	  	  background: #fff;
	  	  display: inline-block;
	  	  width: auto;
	  	  font-size: 14px;
	  	  min-width: 300px;
	  	  height: 40px;
	  	}
	
	.add-update-preview .el-select /deep/ .el-input__inner {
	  	  border: 1px solid #eee;
	  	  border-radius: 0px;
	  	  padding: 0 10px;
	  	  box-shadow: 0 0 0px #4b681d;
	  	  outline: none;
	  	  color: #666;
	  	  background: #fff;
	  	  width: auto;
	  	  font-size: 14px;
	  	  min-width: 300px;
	  	  height: 40px;
	  	}
	
	.add-update-preview .el-date-editor /deep/ .el-input__inner {
	  	  border: 1px solid #eee;
	  	  border-radius: 0px;
	  	  padding: 0 10px 0 30px;
	  	  box-shadow: 0 0 0px #4b681d;
	  	  outline: none;
	  	  color: #666;
	  	  background: #fff;
	  	  width: auto;
	  	  font-size: 14px;
	  	  min-width: 300px;
	  	  height: 40px;
	  	}
	
	.add-update-preview /deep/ .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview /deep/ .upload .upload-img {
	  	  border: 1px solid #eee;
	  	  cursor: pointer;
	  	  border-radius: 0px;
	  	  color: #aaa;
	  	  background: #fff;
	  	  width: 200px;
	  	  font-size: 32px;
	  	  line-height: 100px;
	  	  text-align: center;
	  	  height: 100px;
	  	}
	
	.add-update-preview /deep/ .el-upload-list .el-upload-list__item {
	  	  border: 1px solid #eee;
	  	  cursor: pointer;
	  	  border-radius: 0px;
	  	  color: #aaa;
	  	  background: #fff;
	  	  width: 200px;
	  	  font-size: 32px;
	  	  line-height: 100px;
	  	  text-align: center;
	  	  height: 100px;
	  	}
	
	.add-update-preview /deep/ .el-upload .el-icon-plus {
	  	  border: 1px solid #eee;
	  	  cursor: pointer;
	  	  border-radius: 0px;
	  	  color: #aaa;
	  	  background: #fff;
	  	  width: 200px;
	  	  font-size: 32px;
	  	  line-height: 100px;
	  	  text-align: center;
	  	  height: 100px;
	  	}
	
	.add-update-preview .el-textarea /deep/ .el-textarea__inner {
	  	  border: 1px solid #eee;
	  	  border-radius: 0px;
	  	  padding: 12px;
	  	  box-shadow: 0 0 0px #4b681d;
	  	  outline: none;
	  	  color: #666;
	  	  background: #fff;
	  	  width: 98%;
	  	  font-size: 14px;
	  	  min-height: 120px;
	  	  height: auto;
	  	}
</style>
