//! XIAO RP2040 onboard WS2812 (GPIO12). Active-layer color via PIO.

use embassy_rp::peripherals::PIO0;
use embassy_rp::pio_programs::ws2812::{Grb, PioWs2812, PioWs2812Program};
use rmk::event::LayerChangeEvent;
use rmk::macros::processor;
use smart_leds::RGB8;

pub type Driver = PioWs2812<'static, PIO0, 0, 1, Grb>;

// Dim so the XIAO NeoPixel is readable, not blinding.
const LAYER_COLORS: [RGB8; 6] = [
    RGB8 { r: 30, g: 0, b: 0 },  // alpha — red
    RGB8 { r: 20, g: 0, b: 5 }, // fn_num — magenta
    RGB8 { r: 25, g: 5, b: 0 }, // symbol — orange
    RGB8 { r: 10, g: 0, b: 20 },  // system — purple
    RGB8 { r: 0, g: 15, b: 5 }, // shortcut — teal
    RGB8 { r: 5, g: 5, b: 5 },  // gaming — white
];

#[processor(subscribe = [LayerChangeEvent], poll_interval = 50)]
pub struct Boot {
    _program: PioWs2812Program<'static, PIO0>,
    ws2812: Driver,
    layer: u8,
    dirty: bool,
}

impl Boot {
    pub fn from_parts(program: PioWs2812Program<'static, PIO0>, ws2812: Driver) -> Self {
        Self {
            _program: program,
            ws2812,
            layer: 0,
            dirty: true,
        }
    }

    async fn on_layer_change_event(&mut self, event: LayerChangeEvent) {
        self.layer = event.0;
        self.dirty = true;
    }

    async fn poll(&mut self) {
        if !self.dirty {
            return;
        }
        let color = LAYER_COLORS
            .get(self.layer as usize)
            .copied()
            .unwrap_or(LAYER_COLORS[0]);
        self.ws2812.write(&[color]).await;
        self.dirty = false;
    }
}
