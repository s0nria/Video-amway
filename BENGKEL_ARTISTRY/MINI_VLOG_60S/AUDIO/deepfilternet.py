import soundfile as sf, torch, numpy as np
from df.enhance import enhance, init_df
model, st, _ = init_df('/tmp/claude-0/-home-user-Video-amway/fa6802c6-c075-57c7-8add-c286ad061fa9/scratchpad/dfmodel', log_level='ERROR')
a,sr=sf.read('asal48.wav',dtype='float32'); assert sr==st.sr()
x=torch.from_numpy(a)[None]
y=enhance(model, st, x).squeeze(0).numpy()
sf.write('asal48_df.wav',y,sr); print('ok',sr)
