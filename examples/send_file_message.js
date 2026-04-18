const fs = require('fs');
const path = require('path');
const axios = require('axios');
const FormData = require('form-data');

const domain = process.env.FEISHU_DOMAIN || 'feishu';
const accessToken = process.env.FEISHU_ACCESS_TOKEN;
const receiveId = process.env.FEISHU_RECEIVE_ID;
const filePath = process.env.FEISHU_FILE_PATH;

if (!accessToken || !receiveId || !filePath) {
  throw new Error('Missing FEISHU_ACCESS_TOKEN / FEISHU_RECEIVE_ID / FEISHU_FILE_PATH');
}

async function sendFileMessage() {
  const fileName = path.basename(filePath);
  const form = new FormData();
  form.append('file_name', fileName);
  form.append('parent_type', 'message');
  form.append('parent_node', 'root');
  form.append('file', fs.createReadStream(filePath));

  const uploadResp = await axios.post(
    `https://open.${domain}.cn/open-apis/im/v1/files`,
    form,
    { headers: { ...form.getHeaders(), Authorization: `Bearer ${accessToken}` } }
  );

  const fileKey = uploadResp.data?.data?.file_key;
  if (!fileKey) throw new Error('No file_key returned');

  const messageResp = await axios.post(
    `https://open.${domain}.cn/open-apis/im/v1/messages?receive_id_type=open_id`,
    {
      receive_id: receiveId,
      msg_type: 'file',
      content: JSON.stringify({ file_key: fileKey }),
    },
    { headers: { Authorization: `Bearer ${accessToken}`, 'Content-Type': 'application/json; charset=utf-8' } }
  );

  console.log(JSON.stringify(messageResp.data, null, 2));
}

sendFileMessage().catch((err) => {
  console.error(err.response?.data || err.message);
  process.exit(1);
});
