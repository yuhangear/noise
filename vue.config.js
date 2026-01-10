
module.exports = {


  publicPath: "/", //部署应用包时的基本 URL 
  productionSourceMap: false, //生产环境下不生成 sourceMap
  devServer: {
    //开发环境下，webpack-dev-server 相关配置
    disableHostCheck: true,
    host: "::",
    port: 7080,
    proxy: {
      '/api': {
        target: 'http://192.168.10.128:7080/',//代理地址，这里设置的地址会代替axios中设置的baseURL
        changeOrigin: true,// 如果接口跨域，需要进行这个参数配置
        //ws: true, // proxy websockets
        //pathRewrite方法重写url
        pathRewrite: {
          '^/api': '/'
          //pathRewrite: {'^/api': '/'} 重写之后url为 http://192.168.1.16:8085/xxxx
          //pathRewrite: {'^/api': '/api'} 重写之后url为 http://192.168.1.16:8085/api/xxxx
        }
      }
    },

    before: require('./mock/mock-server.js')


  },
};