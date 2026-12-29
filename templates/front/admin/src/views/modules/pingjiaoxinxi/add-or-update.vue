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
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'" label="评教编号" prop="pingjiaobianhao">
					<el-input v-model="ruleForm.pingjiaobianhao" placeholder="评教编号" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-else-if="ruleForm.pingjiaobianhao" label="评教编号" prop="pingjiaobianhao">
					<el-input v-model="ruleForm.pingjiaobianhao" placeholder="评教编号" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="课程名称" prop="kechengmingcheng">
					<el-input v-model="ruleForm.kechengmingcheng" placeholder="课程名称" clearable  :readonly="ro.kechengmingcheng"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="课程名称" prop="kechengmingcheng">
					<el-input v-model="ruleForm.kechengmingcheng" placeholder="课程名称" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="教师工号" prop="jiaoshigonghao">
					<el-input v-model="ruleForm.jiaoshigonghao" placeholder="教师工号" clearable  :readonly="ro.jiaoshigonghao"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="教师工号" prop="jiaoshigonghao">
					<el-input v-model="ruleForm.jiaoshigonghao" placeholder="教师工号" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="教师姓名" prop="jiaoshixingming">
					<el-input v-model="ruleForm.jiaoshixingming" placeholder="教师姓名" clearable  :readonly="ro.jiaoshixingming"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="教师姓名" prop="jiaoshixingming">
					<el-input v-model="ruleForm.jiaoshixingming" placeholder="教师姓名" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="学号" prop="xuehao">
					<el-input v-model="ruleForm.xuehao" placeholder="学号" clearable  :readonly="ro.xuehao"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="学号" prop="xuehao">
					<el-input v-model="ruleForm.xuehao" placeholder="学号" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-if="type!='info'"  label="姓名" prop="xingming">
					<el-input v-model="ruleForm.xingming" placeholder="姓名" clearable  :readonly="ro.xingming"></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="姓名" prop="xingming">
					<el-input v-model="ruleForm.xingming" placeholder="姓名" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="select" v-if="type!='info'"  label="评分" prop="pingfen">
					<el-select :disabled="ro.pingfen" v-model="ruleForm.pingfen" placeholder="请选择评分" >
						<el-option
							v-for="(item,index) in pingfenOptions"
							v-bind:key="index"
							:label="item"
							:value="item">
						</el-option>
					</el-select>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else class="input" label="评分" prop="pingfen">
					<el-input v-model="ruleForm.pingfen"
						placeholder="评分" readonly></el-input>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="date" v-if="type!='info'" label="评教时间" prop="pingjiaoshijian">
					<el-date-picker
						value-format="yyyy-MM-dd HH:mm:ss"
						v-model="ruleForm.pingjiaoshijian" 
						type="datetime"
						:readonly="ro.pingjiaoshijian"
						placeholder="评教时间"
					></el-date-picker>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' class="input" v-else-if="ruleForm.pingjiaoshijian" label="评教时间" prop="pingjiaoshijian">
					<el-input v-model="ruleForm.pingjiaoshijian" placeholder="评教时间" readonly></el-input>
				</el-form-item>
			</template>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-if="type!='info'"  label="优点" prop="youdian">
					<editor 
						style="min-width: 200px; max-width: 600px;"
						v-model="ruleForm.youdian" 
						class="editor" 
						action="file/upload">
					</editor>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else-if="ruleForm.youdian" label="优点" prop="youdian">
                    <span :style='{"fontSize":"14px","lineHeight":"40px","color":"#333","fontWeight":"500","display":"inline-block"}' v-html="ruleForm.youdian"></span>
                </el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-if="type!='info'"  label="缺点" prop="quedian">
					<editor 
						style="min-width: 200px; max-width: 600px;"
						v-model="ruleForm.quedian" 
						class="editor" 
						action="file/upload">
					</editor>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else-if="ruleForm.quedian" label="缺点" prop="quedian">
                    <span :style='{"fontSize":"14px","lineHeight":"40px","color":"#333","fontWeight":"500","display":"inline-block"}' v-html="ruleForm.quedian"></span>
                </el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-if="type!='info'"  label="建议" prop="jianyi">
					<editor 
						style="min-width: 200px; max-width: 600px;"
						v-model="ruleForm.jianyi" 
						class="editor" 
						action="file/upload">
					</editor>
				</el-form-item>
				<el-form-item :style='{"padding":"10px 20px","boxShadow":"0px 0px 0px 0px #d2b3aa","margin":"0 0 40px 0","borderColor":"#d3a7be","borderRadius":"0px","background":"#fff","borderWidth":"1px","display":"block","width":"48%","minWidth":"500px","borderStyle":"solid"}' v-else-if="ruleForm.jianyi" label="建议" prop="jianyi">
                    <span :style='{"fontSize":"14px","lineHeight":"40px","color":"#333","fontWeight":"500","display":"inline-block"}' v-html="ruleForm.jianyi"></span>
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
				pingjiaobianhao : false,
				kechengmingcheng : false,
				jiaoshigonghao : false,
				jiaoshixingming : false,
				xuehao : false,
				xingming : false,
				pingfen : false,
				youdian : false,
				quedian : false,
				jianyi : false,
				pingjiaoshijian : false,
			},
			
			
			ruleForm: {
				pingjiaobianhao: this.getUUID(),
				kechengmingcheng: '',
				jiaoshigonghao: '',
				jiaoshixingming: '',
				xuehao: '',
				xingming: '',
				pingfen: '',
				youdian: '',
				quedian: '',
				jianyi: '',
				pingjiaoshijian: '',
			},
		
			pingfenOptions: [],

			
			rules: {
				pingjiaobianhao: [
				],
				kechengmingcheng: [
					{ required: true, message: '课程名称不能为空', trigger: 'blur' },
				],
				jiaoshigonghao: [
				],
				jiaoshixingming: [
				],
				xuehao: [
				],
				xingming: [
				],
				pingfen: [
				],
				youdian: [
				],
				quedian: [
				],
				jianyi: [
				],
				pingjiaoshijian: [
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
						if(o=='pingjiaobianhao'){
							this.ruleForm.pingjiaobianhao = obj[o];
							this.ro.pingjiaobianhao = true;
							continue;
						}
						if(o=='kechengmingcheng'){
							this.ruleForm.kechengmingcheng = obj[o];
							this.ro.kechengmingcheng = true;
							continue;
						}
						if(o=='jiaoshigonghao'){
							this.ruleForm.jiaoshigonghao = obj[o];
							this.ro.jiaoshigonghao = true;
							continue;
						}
						if(o=='jiaoshixingming'){
							this.ruleForm.jiaoshixingming = obj[o];
							this.ro.jiaoshixingming = true;
							continue;
						}
						if(o=='xuehao'){
							this.ruleForm.xuehao = obj[o];
							this.ro.xuehao = true;
							continue;
						}
						if(o=='xingming'){
							this.ruleForm.xingming = obj[o];
							this.ro.xingming = true;
							continue;
						}
						if(o=='pingfen'){
							this.ruleForm.pingfen = obj[o];
							this.ro.pingfen = true;
							continue;
						}
						if(o=='youdian'){
							this.ruleForm.youdian = obj[o];
							this.ro.youdian = true;
							continue;
						}
						if(o=='quedian'){
							this.ruleForm.quedian = obj[o];
							this.ro.quedian = true;
							continue;
						}
						if(o=='jianyi'){
							this.ruleForm.jianyi = obj[o];
							this.ro.jianyi = true;
							continue;
						}
						if(o=='pingjiaoshijian'){
							this.ruleForm.pingjiaoshijian = obj[o];
							this.ro.pingjiaoshijian = true;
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
					if(((json.xuehao!=''&&json.xuehao) || json.xuehao==0) && this.$storage.get("role")!="管理员"){
						this.ruleForm.xuehao = json.xuehao
						this.ro.xuehao = true;
					}
					if(((json.xingming!=''&&json.xingming) || json.xingming==0) && this.$storage.get("role")!="管理员"){
						this.ruleForm.xingming = json.xingming
						this.ro.xingming = true;
					}
				} else {
					this.$message.error(data.msg);
				}
			});
			
            this.pingfenOptions = "1,2,3,4,5".split(',')
			
		},
    // 多级联动参数

    info(id) {
      this.$http({
        url: `pingjiaoxinxi/info/${id}`,
        method: "get"
      }).then(({ data }) => {
        if (data && data.code === 0) {
        this.ruleForm = data.data;
        //解决前台上传图片后台不显示的问题
        let reg=new RegExp('../../../upload','g')//g代表全部
        this.ruleForm.youdian = this.ruleForm.youdian.replace(reg,'../../../djangodx74b/upload');
        this.ruleForm.quedian = this.ruleForm.quedian.replace(reg,'../../../djangodx74b/upload');
        this.ruleForm.jianyi = this.ruleForm.jianyi.replace(reg,'../../../djangodx74b/upload');
        } else {
          this.$message.error(data.msg);
        }
      });
    },


    // 提交
    onSubmit() {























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
				url: "pingjiaoxinxi/page", 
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
					   url: `pingjiaoxinxi/${!this.ruleForm.id ? "save" : "update"}`,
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
						 this.parent.pingjiaoxinxiCrossAddOrUpdateFlag = false;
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
			   url: `pingjiaoxinxi/${!this.ruleForm.id ? "save" : "update"}`,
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
				 this.parent.pingjiaoxinxiCrossAddOrUpdateFlag = false;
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
      this.parent.pingjiaoxinxiCrossAddOrUpdateFlag = false;
      this.parent.contentStyleChange();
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
