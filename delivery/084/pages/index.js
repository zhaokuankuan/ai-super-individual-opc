Page({
 data:{rows:[],total:0},
 typing(e){this.minutes=Number(e.detail.value)},
 onShow(){this.loadDay()},
 loadDay(){this.day=new Date().toDateString();const rows=wx.getStorageSync(this.day)||[];this.setData({rows,total:rows.reduce((a,b)=>a+b,0)})},
 add(){if(!Number.isInteger(this.minutes)||this.minutes<1)return;this.loadDay();wx.setStorageSync(this.day,[...this.data.rows,this.minutes]);this.loadDay()}
})