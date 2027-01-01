import {THREE,scene,V,H} from './kit.js';import {DR,poseD,AM,SET,P,EX} from './mundo.js';
import {RB,poseR,MK,usar,M2,RM,poseM,GE} from './robots.js';import * as CZ from './coraza.js';import * as XX from './extra.js';import * as CI from './ciudad.js';import {iniciar} from './motor.js';
window.K={...CI,...CZ,...XX,THREE,scene,V,H,DR,poseD,AM,SET,P,EX,RB,poseR,MK,usar,M2,RM,poseM,GE};await iniciar();
