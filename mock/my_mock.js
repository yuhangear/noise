import axios from 'axios';
import MockAdapter from 'axios-mock-adapter';

// 创建一个 axios mock 适配器
const mock = new MockAdapter(axios);

// 模拟一个 GET 请求
mock.onGet('/api/users').reply(200, {
  data: [
    { id: 1, name: 'John Doe' },
    { id: 2, name: 'Jane Smith' },
  ],
});

// 模拟一个 POST 请求
mock.onPost('/api/users').reply(201, {
  data: { id: 3, name: 'New User' },
});

// 模拟一个 PUT 请求
mock.onPut('/api/users/1').reply(200, {
  data: { id: 1, name: 'Updated User' },
});

// 模拟一个 DELETE 请求
mock.onDelete('/api/users/1').reply(204);


export default mock;
