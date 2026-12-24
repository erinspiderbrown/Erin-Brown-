from rembg import remove, new_session
from PIL import Image
im=Image.open('ph/safp08a.jpg').convert('RGB'); o=remove(im,session=new_session('u2net_human_seg'),post_process_mask=False); o.save('cover/src/saf_cut.png'); print(o.size)
