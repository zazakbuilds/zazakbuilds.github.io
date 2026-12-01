import { env, pipeline } from 'https://cdn.jsdelivr.net/npm/@xenova/transformers@2.17.2/dist/transformers.min.js';
env.allowLocalModels = false;
env.backends.onnx.wasm.numThreads = 1;
let model;
self.onmessage = async ({data}) => {
  try {
    model ||= pipeline('automatic-speech-recognition', 'Xenova/whisper-tiny', {quantized:true});
    const recognize = await model;
    if (!data.samples) { self.postMessage({id:data.id}); return; }
    const result = await recognize(data.samples, {
      language:data.language, task:'transcribe', max_new_tokens:48, do_sample:false
    });
    self.postMessage({id:data.id,text:result.text.trim()});
  } catch (error) {
    model = null;
    self.postMessage({id:data.id,error:String(error.message || error)});
  }
};