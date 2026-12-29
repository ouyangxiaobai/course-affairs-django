#coding:utf-8
__author__ = "ila"
from django.db import models

from .model import BaseModel

from datetime import datetime



class xuesheng(BaseModel):
    __doc__ = u'''xuesheng'''
    __tablename__ = 'xuesheng'

    __loginUser__='xuehao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='xuehao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    xuehao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='学号' )
    xingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='姓名' )
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    yuanxi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='院系' )
    banji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='班级' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    '''
    xuehao=VARCHAR
    xingming=VARCHAR
    xingbie=VARCHAR
    mima=VARCHAR
    shouji=VARCHAR
    yuanxi=VARCHAR
    banji=VARCHAR
    touxiang=Text
    '''
    class Meta:
        db_table = 'xuesheng'
        verbose_name = verbose_name_plural = '学生'
class jiaoshi(BaseModel):
    __doc__ = u'''jiaoshi'''
    __tablename__ = 'jiaoshi'

    __loginUser__='jiaoshigonghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='jiaoshigonghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    jiaoshigonghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='教师工号' )
    jiaoshixingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='教师姓名' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    xingbie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='性别' )
    zhicheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='职称' )
    dianhua=models.CharField ( max_length=255,null=False, unique=False, verbose_name='电话' )
    zhaopian=models.TextField   (  null=True, unique=False, verbose_name='照片' )
    jianjie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='简介' )
    '''
    jiaoshigonghao=VARCHAR
    jiaoshixingming=VARCHAR
    mima=VARCHAR
    xingbie=VARCHAR
    zhicheng=VARCHAR
    dianhua=VARCHAR
    zhaopian=Text
    jianjie=VARCHAR
    '''
    class Meta:
        db_table = 'jiaoshi'
        verbose_name = verbose_name_plural = '教师'
class kechengleixing(BaseModel):
    __doc__ = u'''kechengleixing'''
    __tablename__ = 'kechengleixing'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kechengleixing=models.CharField ( max_length=255,null=False,unique=True, verbose_name='课程类型' )
    '''
    kechengleixing=VARCHAR
    '''
    class Meta:
        db_table = 'kechengleixing'
        verbose_name = verbose_name_plural = '课程类型'
class kechengxinxi(BaseModel):
    __doc__ = u'''kechengxinxi'''
    __tablename__ = 'kechengxinxi'



    __authTables__={'jiaoshigonghao':'jiaoshi',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='是'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='是'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kechengmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程名称' )
    fengmian=models.TextField   (  null=True, unique=False, verbose_name='封面' )
    kechengleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程类型' )
    xueshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学时' )
    xuefen=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学分' )
    shangkeshijian=models.CharField ( max_length=255, null=True, unique=False, verbose_name='上课时间' )
    kaikeshijian=models.DateField   (  null=True, unique=False, verbose_name='开课时间' )
    jieshuriqi=models.DateField   (  null=True, unique=False, verbose_name='结束日期' )
    kechengneirong=models.TextField   (  null=True, unique=False, verbose_name='课程内容' )
    kaohefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='考核方式' )
    renshu=models.IntegerField  (  null=True, unique=False, verbose_name='人数' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    clicktime=models.DateTimeField  (  null=True, unique=False, verbose_name='最近点击时间' )
    clicknum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='点击次数' )
    '''
    kechengmingcheng=VARCHAR
    fengmian=Text
    kechengleixing=VARCHAR
    xueshi=VARCHAR
    xuefen=VARCHAR
    shangkeshijian=VARCHAR
    kaikeshijian=Date
    jieshuriqi=Date
    kechengneirong=Text
    kaohefangshi=VARCHAR
    renshu=Integer
    jiaoshigonghao=VARCHAR
    clicktime=DateTime
    clicknum=Integer
    '''
    class Meta:
        db_table = 'kechengxinxi'
        verbose_name = verbose_name_plural = '课程信息'
class xuankexinxi(BaseModel):
    __doc__ = u'''xuankexinxi'''
    __tablename__ = 'xuankexinxi'



    __authTables__={'jiaoshigonghao':'jiaoshi','xuehao':'xuesheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kechengmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程名称' )
    fengmian=models.TextField   (  null=True, unique=False, verbose_name='封面' )
    kechengleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程类型' )
    xueshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学时' )
    shangkeshijian=models.CharField ( max_length=255, null=True, unique=False, verbose_name='上课时间' )
    xuefen=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学分' )
    kaikeshijian=models.CharField ( max_length=255, null=True, unique=False, verbose_name='开课时间' )
    jieshuriqi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='结束日期' )
    kaohefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='考核方式' )
    renshu=models.IntegerField  ( null=False, unique=False, verbose_name='人数' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    shenqingshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='申请时间' )
    zhuangtai=models.CharField ( max_length=255, null=True, unique=False, verbose_name='状态' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    '''
    kechengmingcheng=VARCHAR
    fengmian=Text
    kechengleixing=VARCHAR
    xueshi=VARCHAR
    shangkeshijian=VARCHAR
    xuefen=VARCHAR
    kaikeshijian=VARCHAR
    jieshuriqi=VARCHAR
    kaohefangshi=VARCHAR
    renshu=Integer
    jiaoshigonghao=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    shenqingshijian=DateTime
    zhuangtai=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    '''
    class Meta:
        db_table = 'xuankexinxi'
        verbose_name = verbose_name_plural = '选课信息'
class tuikexinxi(BaseModel):
    __doc__ = u'''tuikexinxi'''
    __tablename__ = 'tuikexinxi'



    __authTables__={'jiaoshigonghao':'jiaoshi','xuehao':'xuesheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kechengbianhao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='课程编号' )
    kechengmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='课程名称' )
    fengmian=models.TextField   (  null=True, unique=False, verbose_name='封面' )
    kechengleixing=models.CharField ( max_length=255, null=True, unique=False, verbose_name='课程类型' )
    xueshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学时' )
    xuefen=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学分' )
    kaikeshijian=models.CharField ( max_length=255, null=True, unique=False, verbose_name='开课时间' )
    jieshuriqi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='结束日期' )
    kaohefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='考核方式' )
    renshu=models.IntegerField  (  null=True, unique=False, verbose_name='人数' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    quxiaoyuanyin=models.CharField ( max_length=255,null=False, unique=False, verbose_name='取消原因' )
    quxiaoshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='取消时间' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    '''
    kechengbianhao=VARCHAR
    kechengmingcheng=VARCHAR
    fengmian=Text
    kechengleixing=VARCHAR
    xueshi=VARCHAR
    xuefen=VARCHAR
    kaikeshijian=VARCHAR
    jieshuriqi=VARCHAR
    kaohefangshi=VARCHAR
    renshu=Integer
    jiaoshigonghao=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    quxiaoyuanyin=VARCHAR
    quxiaoshijian=DateTime
    sfsh=VARCHAR
    shhf=Text
    '''
    class Meta:
        db_table = 'tuikexinxi'
        verbose_name = verbose_name_plural = '退课信息'
class xueshengchengji(BaseModel):
    __doc__ = u'''xueshengchengji'''
    __tablename__ = 'xueshengchengji'



    __authTables__={'jiaoshigonghao':'jiaoshi','xuehao':'xuesheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kechengmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程名称' )
    kechengleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程类型' )
    xueshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学时' )
    xuefen=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学分' )
    kaikeshijian=models.CharField ( max_length=255, null=True, unique=False, verbose_name='开课时间' )
    jieshuriqi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='结束日期' )
    kaohefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='考核方式' )
    renshu=models.IntegerField  (  null=True, unique=False, verbose_name='人数' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    pingfen=models.FloatField   ( null=False, unique=False, verbose_name='评分' )
    pingyu=models.TextField   ( null=False, unique=False, verbose_name='评语' )
    pingfenshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='评分时间' )
    crossuserid=models.BigIntegerField  (  null=True, unique=False, verbose_name='跨表用户id' )
    crossrefid=models.BigIntegerField  (  null=True, unique=False, verbose_name='跨表主键id' )
    '''
    kechengmingcheng=VARCHAR
    kechengleixing=VARCHAR
    xueshi=VARCHAR
    xuefen=VARCHAR
    kaikeshijian=VARCHAR
    jieshuriqi=VARCHAR
    kaohefangshi=VARCHAR
    renshu=Integer
    jiaoshigonghao=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    pingfen=Float
    pingyu=Text
    pingfenshijian=DateTime
    crossuserid=BigInteger
    crossrefid=BigInteger
    '''
    class Meta:
        db_table = 'xueshengchengji'
        verbose_name = verbose_name_plural = '学生成绩'
class pingjiaoxinxi(BaseModel):
    __doc__ = u'''pingjiaoxinxi'''
    __tablename__ = 'pingjiaoxinxi'



    __authTables__={'jiaoshigonghao':'jiaoshi','xuehao':'xuesheng',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    pingjiaobianhao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='评教编号' )
    kechengmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程名称' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    jiaoshixingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师姓名' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    pingfen=models.CharField ( max_length=255, null=True, unique=False, verbose_name='评分' )
    youdian=models.TextField   (  null=True, unique=False, verbose_name='优点' )
    quedian=models.TextField   (  null=True, unique=False, verbose_name='缺点' )
    jianyi=models.TextField   (  null=True, unique=False, verbose_name='建议' )
    pingjiaoshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='评教时间' )
    '''
    pingjiaobianhao=VARCHAR
    kechengmingcheng=VARCHAR
    jiaoshigonghao=VARCHAR
    jiaoshixingming=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    pingfen=VARCHAR
    youdian=Text
    quedian=Text
    jianyi=Text
    pingjiaoshijian=DateTime
    '''
    class Meta:
        db_table = 'pingjiaoxinxi'
        verbose_name = verbose_name_plural = '评教信息'
class banjikebiao(BaseModel):
    __doc__ = u'''banjikebiao'''
    __tablename__ = 'banjikebiao'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    kebiaomingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='课表名称' )
    kebiaotupian=models.TextField   (  null=True, unique=False, verbose_name='课表图片' )
    banji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='班级' )
    banjimingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='班级名称' )
    kebiaojianjie=models.TextField   (  null=True, unique=False, verbose_name='课表简介' )
    kebiaoanpai=models.TextField   (  null=True, unique=False, verbose_name='课表安排' )
    '''
    kebiaomingcheng=VARCHAR
    kebiaotupian=Text
    banji=VARCHAR
    banjimingcheng=VARCHAR
    kebiaojianjie=Text
    kebiaoanpai=Text
    '''
    class Meta:
        db_table = 'banjikebiao'
        verbose_name = verbose_name_plural = '班级课表'
class jiaoshixinxi(BaseModel):
    __doc__ = u'''jiaoshixinxi'''
    __tablename__ = 'jiaoshixinxi'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    jiaoshibianhao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='教室编号' )
    jiaoshimingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教室名称' )
    jiaoshileixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='教室类型' )
    jiaoshitupian=models.TextField   ( null=False, unique=False, verbose_name='教室图片' )
    jiaoshiweizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教室位置' )
    jiaoshishebei=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教室设备' )
    jiaoshijieshao=models.TextField   (  null=True, unique=False, verbose_name='教室介绍' )
    '''
    jiaoshibianhao=VARCHAR
    jiaoshimingcheng=VARCHAR
    jiaoshileixing=VARCHAR
    jiaoshitupian=Text
    jiaoshiweizhi=VARCHAR
    jiaoshishebei=VARCHAR
    jiaoshijieshao=Text
    '''
    class Meta:
        db_table = 'jiaoshixinxi'
        verbose_name = verbose_name_plural = '教室信息'
class banji(BaseModel):
    __doc__ = u'''banji'''
    __tablename__ = 'banji'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    banji=models.CharField ( max_length=255,null=False,unique=True, verbose_name='班级' )
    banjijieshao=models.TextField   (  null=True, unique=False, verbose_name='班级介绍' )
    '''
    banji=VARCHAR
    banjijieshao=Text
    '''
    class Meta:
        db_table = 'banji'
        verbose_name = verbose_name_plural = '班级'
class zhongkaotongzhi(BaseModel):
    __doc__ = u'''zhongkaotongzhi'''
    __tablename__ = 'zhongkaotongzhi'



    __authTables__={'xuehao':'xuesheng','jiaoshigonghao':'jiaoshi',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    tongzhibiaoti=models.CharField ( max_length=255,null=False, unique=False, verbose_name='通知标题' )
    fasongshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='发送时间' )
    tongzhineirong=models.TextField   (  null=True, unique=False, verbose_name='通知内容' )
    kechengmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='课程名称' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    jiaoshixingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师姓名' )
    zhongkaoyuanyin=models.CharField ( max_length=255, null=True, unique=False, verbose_name='重考原因' )
    '''
    tongzhibiaoti=VARCHAR
    fasongshijian=DateTime
    tongzhineirong=Text
    kechengmingcheng=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    jiaoshigonghao=VARCHAR
    jiaoshixingming=VARCHAR
    zhongkaoyuanyin=VARCHAR
    '''
    class Meta:
        db_table = 'zhongkaotongzhi'
        verbose_name = verbose_name_plural = '重考通知'
class zhongxiutongzhi(BaseModel):
    __doc__ = u'''zhongxiutongzhi'''
    __tablename__ = 'zhongxiutongzhi'



    __authTables__={'xuehao':'xuesheng','jiaoshigonghao':'jiaoshi',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    tongzhibiaoti=models.CharField ( max_length=255, null=True, unique=False, verbose_name='通知标题' )
    fasongshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='发送时间' )
    kechengmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='课程名称' )
    xuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='学号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    jiaoshigonghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师工号' )
    jiaoshixingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='教师姓名' )
    zhongxiuyuanyin=models.CharField ( max_length=255, null=True, unique=False, verbose_name='重修原因' )
    tongzhineirong=models.CharField ( max_length=255, null=True, unique=False, verbose_name='通知内容' )
    '''
    tongzhibiaoti=VARCHAR
    fasongshijian=DateTime
    kechengmingcheng=VARCHAR
    xuehao=VARCHAR
    xingming=VARCHAR
    jiaoshigonghao=VARCHAR
    jiaoshixingming=VARCHAR
    zhongxiuyuanyin=VARCHAR
    tongzhineirong=VARCHAR
    '''
    class Meta:
        db_table = 'zhongxiutongzhi'
        verbose_name = verbose_name_plural = '重修通知'
class storeup(BaseModel):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    refid=models.BigIntegerField  (  null=True, unique=False, verbose_name='商品id' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    type=models.CharField ( max_length=255, null=True, unique=False,default='1', verbose_name='类型(1:收藏,21:赞,22:踩,31:竞拍参与,41:关注)' )
    inteltype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='推荐类型' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    '''
    userid=BigInteger
    refid=BigInteger
    tablename=VARCHAR
    name=VARCHAR
    picture=Text
    type=VARCHAR
    inteltype=VARCHAR
    remark=VARCHAR
    '''
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = '收藏表'
class news(BaseModel):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题' )
    introduction=models.TextField   (  null=True, unique=False, verbose_name='简介' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    content=models.TextField   ( null=False, unique=False, verbose_name='内容' )
    '''
    title=VARCHAR
    introduction=Text
    picture=Text
    content=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '公告信息'
