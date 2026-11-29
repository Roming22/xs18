#![no_main]
#![no_std]

mod neopixel;

use rmk::macros::rmk_keyboard;

#[rmk_keyboard]
mod keyboard {
    // Include PIO0 so the onboard WS2812 can use embassy's PIO driver.
    #[Override(bind_interrupt)]
    fn bind_interrupt() {
        use ::embassy_rp::bind_interrupts;
        bind_interrupts!(struct Irqs {
            USBCTRL_IRQ => ::embassy_rp::usb::InterruptHandler<::embassy_rp::peripherals::USB>;
            DMA_IRQ_0 => ::embassy_rp::dma::InterruptHandler<::embassy_rp::peripherals::DMA_CH0>,
                ::embassy_rp::dma::InterruptHandler<::embassy_rp::peripherals::DMA_CH1>;
            PIO0_IRQ_0 => ::embassy_rp::pio::InterruptHandler<::embassy_rp::peripherals::PIO0>;
        });
    }

    #[register_processor(poll)]
    fn neopixel_boot() -> crate::neopixel::Boot {
        use embassy_rp::pio::Pio;
        use embassy_rp::pio_programs::ws2812::{PioWs2812, PioWs2812Program};

        let Pio {
            mut common, sm0, ..
        } = Pio::new(p.PIO0, Irqs);
        let program = PioWs2812Program::new(&mut common);
        let ws2812 = PioWs2812::new(&mut common, sm0, p.DMA_CH0, Irqs, p.PIN_12, &program);
        crate::neopixel::Boot::from_parts(program, ws2812)
    }
}
