//! XIAO RP2040 onboard WS2812 (GPIO12). Dim red via PIO.

use embassy_rp::peripherals::PIO0;
use embassy_rp::pio_programs::ws2812::{Grb, PioWs2812, PioWs2812Program};
use rmk::event::LedIndicatorEvent;
use rmk::macros::processor;
use smart_leds::RGB8;

pub type Driver = PioWs2812<'static, PIO0, 0, 1, Grb>;

#[processor(subscribe = [LedIndicatorEvent], poll_interval = 50)]
pub struct Boot {
    _program: PioWs2812Program<'static, PIO0>,
    ws2812: Driver,
    done: bool,
}

impl Boot {
    pub fn from_parts(program: PioWs2812Program<'static, PIO0>, ws2812: Driver) -> Self {
        Self {
            _program: program,
            ws2812,
            done: false,
        }
    }

    async fn on_led_indicator_event(&mut self, _event: LedIndicatorEvent) {}

    async fn poll(&mut self) {
        if self.done {
            return;
        }
        self.ws2812
            .write(&[RGB8 {
                r: 40,
                g: 0,
                b: 0,
            }])
            .await;
        self.done = true;
    }
}
