# SCHEMA — BINDING DATA & INTERFACE CONTRACT

Agent: do not change this file. If something here is impossible, log it in DECISIONS.md and ask the human via MANUAL_STEPS.md. The human's own recordings will follow §2 and §5, so all code must work on them unchanged.

## 1. Vision datasets (COCO)
- JSON keys: `images[{id,file_name,width,height,source,sequence_id,t_ms(optional)}]`, `annotations[{id,image_id,category_id,bbox[x,y,w,h],area,iscrowd=0}]`, `categories[{id:1,name:"fire"},{id:2,name:"smoke"}]`.
- Background images are listed in `images` with no annotations.
- `splits.json`: `{"train":[image_id...],"val":[...],"test":[...]}`; seed 42; grouped by `sequence_id`/source. Immutable after creation.
- `clean_test_ids.json`: test ids after cross-dataset de-duplication.
- Frame index for replayable video: `frames.csv` columns `frame_id,t_ms,path`.

## 2. Sensor sessions (Parquet, one file per session)
Path: `datasets/processed/<name>/sessions/<session_id>.parquet`. Long format, one row per sample.

| Column | Type | Meaning |
|---|---|---|
| `t_ms` | int64 | Monotonic ms since session start (MCU clock after sync) |
| `sensor_id` | string | canonical id, see list |
| `value` | float32 | measurement in canonical unit |
| `unit` | string | e.g. `degC`, `pct`, `adc_raw`, `ppm`, `deg`, `bool` |
| `session_id` | string | |
| `label_event` | int8 | 0 = no fire event, 1 = fire event active, -1 = unlabeled |
| `label_severity` | Int8 (nullable) | 0 none, 1 low, 2 medium, 3 high (default scale; scale is configurable, see §4) |
| `source_dataset` | string | |

Canonical `sensor_id`s: `flame_ch0 … flame_ch4` (0–1 normalized activation; raw ADC goes in a sibling row `flame_ch{i}_raw`), `mq2_adc`, `mq2_ppm_est` (optional), `dht_temp_c`, `dht_hum_pct`, `ir_obj_c`, `ir_amb_c`, `pan_deg`, `tilt_deg`, `servo_mode`, `tvoc_ppb`, `eco2_ppm`, `h2_raw`, `ethanol_raw`, `pm1`, `pm25`, `pressure_hpa`, `temp_c_generic`, `hum_pct_generic`, `smoke_obsc_pct_per_m`, `gas_<name>`. Unknown vendor sensors: `src:<original_column_name>`.

`sessions.csv` (one row per session): `session_id,source_dataset,scenario,is_negative(0/1),duration_s,t_onset_ms(nullable),t_alarm_ref_ms(nullable),location_pan_deg(nullable),location_tilt_deg(nullable),distance_cm(nullable),split(train|val|test),notes`.
Splits are by session. `is_negative=1` means the entire session contains no fire (nuisance or baseline).

## 3. Python interfaces (`fireharness/schema.py`)
```python
@dataclass
class SensorSample:
    t_ms: int
    values: dict[str, float]          # canonical sensor_id -> value (latest values)

@dataclass
class Decision:
    t_ms: int
    alarm: bool
    severity: int                      # 0..3 default
    pan_deg: float | None = None       # fire location estimate
    tilt_deg: float | None = None
    wake_vision: bool = False          # request frames for next step
    suspicion: float | None = None     # 0..1, MCU-side score if applicable
    mpu_commands: dict | None = None   # e.g. coarse target; ignored during mpu_down fault
    meta: dict | None = None

class VisionDetector(ABC):
    name: str
    def predict(self, frame: np.ndarray) -> list[tuple[int, float, tuple[float,float,float,float]]]: ...  # (class_id, score, xyxy)
class SensorModel(ABC):
    name: str
    def predict(self, window: pd.DataFrame) -> tuple[float, int]: ...  # (score 0..1, severity)
class FusionModel(ABC):
    name: str
    def predict(self, frame_feats: np.ndarray, sensor_feats: np.ndarray) -> tuple[float, int]: ...
class System(ABC):
    name: str
    always_vision: bool = False
    def reset(self) -> None: ...
    def step(self, sample: SensorSample, frame: np.ndarray | None) -> Decision: ...
```

## 4. Severity scale
Default ordinal: 0 none, 1 low (small, contained flame/smoke), 2 medium, 3 high. The human has NOT finalized this. Keep the number of levels and thresholds in `configs/severity.yaml` and never hard-code. Datasets without severity labels leave `label_severity` null; severity metrics are skipped, never faked.

## 5. Human's future recordings (compatibility)
Same §2 format with these additional canonical `sensor_id`s per timestamped row: `flame_ch0..4`, `flame_ch0_raw..4_raw`, `mq2_adc`, `dht_temp_c`, `dht_hum_pct`, `ir_obj_c`, `ir_amb_c`, `pan_deg`, `tilt_deg`, `servo_mode`, `mcu_state`, `suspicion`, plus a `frames.csv` with `frame_id,t_ms_pi,t_ms_mcu_est,path` and a `sync.json` with clock-offset estimates. `sessions.csv` columns from §2 plus `ground_truth_pan_deg, ground_truth_tilt_deg, distance_cm, source_type (candle|lighter|tray|…|halogen|sun|heat_gun|steam|cooking|…)`.
Harness code must treat missing sensors as NaN-valid, never as failures.
