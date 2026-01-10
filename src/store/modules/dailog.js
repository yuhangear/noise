
// dispatch =>actions,用来触发异步操作的方法。
// 在store中注册了mutation和action，在组件中用dispatch调用action，然后action用commit调用mutation


const state={
    showUser:false,
    showList:false,
};
const getters={
    isShow(state){
       return state.showUser;
    },
    listShow(state){
        return state.showList;
     }
}
const mutations={
    hide(state){
        state.showUser=false;
    },
    show(state){
        state.showUser=true;
    },
    hideList(state){
        state.showList=false;
    },
    showList(state){
        state.showList=true;
    }
}
const actions={
    showDailog({commit}){
        commit('show');
    },
    hideDailog({commit}){
        commit('hide');
    },
    showDailog2({commit}){
        commit('showList');
    },
    hideDailog2({commit}){
        commit('hideList');
    }
}
export default{
    namespaced:true,
    getters,
    mutations,
    actions,
    state
}