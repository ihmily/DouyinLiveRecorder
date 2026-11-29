// PyO3 扩展入口。M1 仅骨架:注册模块与版本探测函数,证明 abi3 工具链可用;
// M2 按规格 §2.1 清单逐函数下沉,迁移契约见 docs/rust-acceleration/spec-phase1-url-matching.md。
// 扩展内禁止 I/O / 日志 / 全局状态(规格 §3.3),只做纯计算。
use pyo3::prelude::*;

// PyO3 返回版本字符串,供 Python 侧探测扩展可用性与版本对账。
#[pyfunction]
fn core_version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

#[pymodule]
#[pyo3(name = "_dlr_core")]
fn dlr_core(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(core_version, m)?)?;
    Ok(())
}
